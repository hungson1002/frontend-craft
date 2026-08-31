#!/usr/bin/env python3
"""Render, anonymize, and score deterministic gates for a tournament run."""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import random
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from collections import Counter
from pathlib import Path
from typing import Any

import yaml
from websockets.sync.client import connect

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_frontend import audit_file


ROOT = Path(__file__).resolve().parents[1]
CASES_FILE = ROOT / "evals" / "cases.yaml"
DEFAULT_RUN = ROOT / "benchmark-runs" / "comprehensive-v1"
VIEWPORTS = [(320, 844), (390, 844), (768, 900), (1024, 900), (1440, 1000)]
SEED = 20260823


def chrome_path() -> Path:
    candidates = [
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    raise RuntimeError("Chrome or Edge was not found")


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


class CDP:
    def __init__(self, url: str) -> None:
        self.ws = connect(url, max_size=50_000_000)
        self.sequence = 0
        self.events: list[dict[str, Any]] = []

    def close(self) -> None:
        self.ws.close()

    def call(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        self.sequence += 1
        request_id = self.sequence
        self.ws.send(json.dumps({"id": request_id, "method": method, "params": params or {}}))
        while True:
            message = json.loads(self.ws.recv())
            if message.get("id") == request_id:
                if "error" in message:
                    raise RuntimeError(f"CDP {method}: {message['error']}")
                return message.get("result", {})
            self.events.append(message)

    def evaluate(self, expression: str) -> Any:
        result = self.call("Runtime.evaluate", {"expression": expression, "returnByValue": True, "awaitPromise": True})
        if result.get("exceptionDetails"):
            raise RuntimeError(str(result["exceptionDetails"]))
        return result["result"].get("value")


def wait_for_debugger(port: int, timeout: float = 12) -> str:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/json", timeout=1) as response:
                pages = json.load(response)
            return next(page["webSocketDebuggerUrl"] for page in pages if page.get("type") == "page")
        except Exception:
            time.sleep(0.1)
    raise RuntimeError("Chrome debugger did not start")


def navigate(cdp: CDP, url: str, width: int, height: int) -> None:
    cdp.events.clear()
    cdp.call("Emulation.setDeviceMetricsOverride", {"width": width, "height": height, "deviceScaleFactor": 1, "mobile": width < 768})
    cdp.call("Page.navigate", {"url": url})
    time.sleep(0.4)


def screenshot(cdp: CDP, destination: Path) -> None:
    metrics = cdp.call("Page.getLayoutMetrics")
    content = metrics["cssContentSize"]
    width = min(float(content["width"]), 1600)
    height = min(float(content["height"]), 8000)
    encoded = cdp.call(
        "Page.captureScreenshot",
        {"format": "png", "fromSurface": True, "captureBeyondViewport": True, "clip": {"x": 0, "y": 0, "width": width, "height": height, "scale": 1}},
    )["data"]
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(base64.b64decode(encoded))


PAGE_PROBE = r"""
(() => {
  const visible = (node) => { const r=node.getBoundingClientRect(), s=getComputedStyle(node); return r.width>0 && r.height>0 && s.display!=='none' && s.visibility!=='hidden'; };
  const focusables=[...document.querySelectorAll('a[href],button:not([disabled]),input:not([disabled]),select:not([disabled]),textarea:not([disabled]),[tabindex]:not([tabindex="-1"])')].filter(visible);
  const offscreen=focusables.filter(node=>{const r=node.getBoundingClientRect();return r.left < -1 || r.right > innerWidth + 1;}).length;
  const external=[...document.querySelectorAll('[src],[href]')].map(n=>n.src||n.href).filter(v=>/^https?:/i.test(v));
  return {
    title: document.title,
    text: (document.body?.innerText || '').replace(/\s+/g,' ').trim().toLowerCase(),
    counts: {
      headings: document.querySelectorAll('h1,h2,h3,h4,h5,h6').length,
      forms: document.forms.length,
      inputs: document.querySelectorAll('input,select,textarea').length,
      buttons: document.querySelectorAll('button,input[type=button],input[type=submit]').length,
      links: document.querySelectorAll('a[href]').length,
      code_blocks: document.querySelectorAll('pre,code').length,
      rows: document.querySelectorAll('tbody tr,[role=row]').length,
      data_regions: document.querySelectorAll('svg,canvas,table,[role=img],[class*=chart]').length,
      landmarks: document.querySelectorAll('main,nav,header,footer,aside,[role=main],[role=navigation]').length,
      status_regions: document.querySelectorAll('[role=alert],[role=status],[aria-live],dialog').length,
      focusables: focusables.length,
      offscreen_focusables: offscreen
    },
    external: [...new Set(external)],
    motion_declared: [...document.styleSheets].some(sheet=>{try{return [...sheet.cssRules].some(r=>/animation|transition/i.test(r.cssText))}catch(e){return false}}),
    body_size: {width: document.documentElement.scrollWidth, height: document.documentElement.scrollHeight}
  };
})()
"""

INVALID_PROBE = r"""
(async () => {
  const form=document.querySelector('form');
  if(!form) return {form:false, invalid:0, messages:0};
  form.addEventListener('submit', event => event.preventDefault(), {once:true, capture:true});
  try { form.requestSubmit(); } catch(e) {}
  await new Promise(resolve=>setTimeout(resolve,120));
  return {
    form:true,
    invalid: document.querySelectorAll('[aria-invalid=true],:invalid').length,
    messages: [...document.querySelectorAll('[role=alert],[aria-live]')].filter(n=>(n.textContent||'').trim()).length
  };
})()
"""


def score_evidence(case: dict[str, Any], page: dict[str, Any]) -> tuple[float, dict[str, Any]]:
    evidence = case.get("evidence", {})
    text = page.get("text", "")
    groups = evidence.get("term_groups", [])
    group_hits = [any(str(term).lower() in text for term in group) for group in groups]
    minimum = evidence.get("minimum", {})
    counts = page.get("counts", {})
    minimum_ratios = {name: min(1.0, counts.get(name, 0) / required) for name, required in minimum.items()}
    term_score = 20 * (sum(group_hits) / len(group_hits) if group_hits else 1)
    count_score = 10 * (sum(minimum_ratios.values()) / len(minimum_ratios) if minimum_ratios else 1)
    return round(term_score + count_score, 2), {"term_hits": group_hits, "minimum_ratios": minimum_ratios}


def automated_score(case: dict[str, Any], static: dict[str, int], page: dict[str, Any], viewports: list[dict[str, Any]], invalid: dict[str, Any], exceptions: int, reduced_animations: int) -> tuple[float, dict[str, Any]]:
    load = 15 if page.get("title") and page.get("text") and exceptions == 0 else (8 if page.get("text") else 0)
    responsive = 4 * sum(
        not item["overflow"]["horizontalOverflow"]
        and item["page"]["counts"]["offscreen_focusables"] == 0
        and not item["overflow"].get("unownedCollisionSuspects", [])
        and not item["overflow"].get("clippedTextSuspects", [])
        and not item["overflow"].get("smallSvgTextSuspects", [])
        and not item["overflow"].get("chartSizingSuspects", [])
        for item in viewports
    )
    semantics = max(0.0, 15 - static["error"] * 5 - static["warning"] * 1.5 - static["info"] * 0.25)
    evidence_score, evidence_detail = score_evidence(case, page)
    resilience = 5 if (not page.get("motion_declared") or reduced_animations == 0) else 2
    resilience += 5 if page.get("counts", {}).get("status_regions", 0) > 0 or invalid.get("messages", 0) > 0 else 2
    self_contained = 10 if not page.get("external") else 0
    components = {
        "load_and_runtime": load,
        "responsive_integrity": responsive,
        "semantic_and_static_health": round(semantics, 2),
        "requested_task_evidence": evidence_score,
        "resilience_and_reduced_motion": resilience,
        "self_contained_delivery": self_contained,
    }
    total = round(sum(components.values()), 2)
    if any(item["overflow"]["horizontalOverflow"] for item in viewports):
        total = min(total, 79)
    if any(item["overflow"].get("unownedCollisionSuspects", []) or item["overflow"].get("clippedTextSuspects", []) for item in viewports):
        total = min(total, 79)
    return total, {"components": components, "evidence": evidence_detail}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, default=DEFAULT_RUN)
    parser.add_argument("--cases", help="Comma-separated case ids; default those in manifest")
    parser.add_argument("--conditions", help="Comma-separated conditions; default those in manifest")
    args = parser.parse_args()
    run_root = args.run_dir.resolve()
    manifest = json.loads((run_root / "manifest.json").read_text(encoding="utf-8"))
    cases_file = Path(manifest.get("cases_file", CASES_FILE))
    case_data = yaml.safe_load(cases_file.read_text(encoding="utf-8"))["cases"]
    case_ids = args.cases.split(",") if args.cases else manifest["case_ids"]
    conditions = args.conditions.split(",") if args.conditions else manifest["conditions"]
    cases = {case["id"]: case for case in case_data if case["id"] in case_ids}
    repetitions = int(manifest["repetitions"])

    reports = run_root / "reports"
    blind = run_root / "blind"
    reports.mkdir(parents=True, exist_ok=True)
    rng = random.Random(SEED)
    answer_key: dict[str, Any] = {}
    artifacts: list[tuple[dict[str, Any], str, int, str, Path, bool]] = []
    for case_id in case_ids:
        for repetition in range(1, repetitions + 1):
            shuffled = conditions[:]
            rng.shuffle(shuffled)
            key = f"{case_id}/r{repetition}"
            answer_key[key] = {}
            for index, condition in enumerate(shuffled):
                label = chr(ord("A") + index)
                source = run_root / "workspaces" / case_id / condition / f"r{repetition}" / "index.html"
                destination = blind / case_id / f"r{repetition}" / label / "index.html"
                destination.parent.mkdir(parents=True, exist_ok=True)
                available = source.is_file()
                if available:
                    shutil.copy2(source, destination)
                else:
                    destination.write_text(
                        "<!doctype html><html lang='en'><meta name='viewport' content='width=device-width'><title>Artifact unavailable</title><main><h1>Artifact unavailable</h1><p>The generation session did not produce a renderable page.</p></main></html>",
                        encoding="utf-8",
                    )
                answer_key[key][label] = condition
                artifacts.append((cases[case_id], case_id, repetition, label, destination, available))
    (reports / "answer-key.json").write_text(json.dumps(answer_key, indent=2) + "\n", encoding="utf-8")

    port = free_port()
    profile = Path(tempfile.mkdtemp(prefix="frontend-tournament-chrome-"))
    chrome = subprocess.Popen(
        [str(chrome_path()), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--no-default-browser-check", f"--remote-debugging-port={port}", "--remote-allow-origins=*", f"--user-data-dir={profile}", "about:blank"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    cdp: CDP | None = None
    output: dict[str, Any] = {"viewports": VIEWPORTS, "entries": {}}
    viewport_probe = (ROOT / "scripts" / "viewport_probe.js").read_text(encoding="utf-8")
    try:
        cdp = CDP(wait_for_debugger(port))
        cdp.call("Page.enable")
        cdp.call("Runtime.enable")
        for case, case_id, repetition, label, page_path, available in artifacts:
            entry_key = f"{case_id}/r{repetition}/{label}"
            if not available:
                url = page_path.resolve().as_uri()
                for width, height, size in ((390, 844, "mobile"), (1440, 1000, "desktop")):
                    navigate(cdp, url, width, height)
                    screenshot(cdp, reports / "screens" / case_id / f"r{repetition}" / f"{label}-{size}.png")
                output["entries"][entry_key] = {"status": "missing", "score": 0}
                print(f"[  0.0] {entry_key} (missing)", flush=True)
                continue
            findings = audit_file(page_path)
            static = Counter(item.severity for item in findings)
            url = page_path.resolve().as_uri()
            rendered: list[dict[str, Any]] = []
            page_info: dict[str, Any] = {}
            for width, height in VIEWPORTS:
                navigate(cdp, url, width, height)
                info = cdp.evaluate(PAGE_PROBE)
                overflow = cdp.evaluate(viewport_probe)
                rendered.append({"width": width, "height": height, "overflow": overflow, "page": info})
                if width == 390:
                    screenshot(cdp, reports / "screens" / case_id / f"r{repetition}" / f"{label}-mobile.png")
                if width == 1440:
                    screenshot(cdp, reports / "screens" / case_id / f"r{repetition}" / f"{label}-desktop.png")
                    page_info = info
            exceptions = sum(event.get("method") == "Runtime.exceptionThrown" for event in cdp.events)
            navigate(cdp, url, 390, 844)
            invalid = cdp.evaluate(INVALID_PROBE)
            navigate(cdp, url, 390, 844)
            cdp.call("Emulation.setEmulatedMedia", {"features": [{"name": "prefers-reduced-motion", "value": "reduce"}]})
            time.sleep(0.12)
            reduced_animations = cdp.evaluate("document.getAnimations().filter(a=>a.playState==='running').length")
            cdp.call("Emulation.setEmulatedMedia", {"features": [{"name": "prefers-reduced-motion", "value": "no-preference"}]})
            score, detail = automated_score(case, static, page_info, rendered, invalid, exceptions, reduced_animations)
            output["entries"][entry_key] = {
                "status": "rendered",
                "sha256": hashlib.sha256(page_path.read_bytes()).hexdigest(),
                "score": score,
                "score_detail": detail,
                "static": dict(static),
                "findings": [{"severity": item.severity, "code": item.code, "line": item.line} for item in findings],
                "page": page_info,
                "viewports": rendered,
                "invalid_submit": invalid,
                "runtime_exceptions": exceptions,
                "reduced_motion_active_animations": reduced_animations,
            }
            print(f"[{score:5.1f}] {entry_key}", flush=True)
    finally:
        if cdp:
            cdp.close()
        chrome.terminate()
        try:
            chrome.wait(timeout=5)
        except subprocess.TimeoutExpired:
            chrome.kill()
        shutil.rmtree(profile, ignore_errors=True)
    (reports / "automated.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
