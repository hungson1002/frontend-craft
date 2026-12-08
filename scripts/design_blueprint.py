#!/usr/bin/env python3
"""Dependency-free visual morphology, design dials, and stack blueprint resolver.

Usage:
    python scripts/design_blueprint.py "<brief or query>" [--project-dir "<path>"]
        [--stack auto|nextjs|react-vite|tailwind-v4|shadcn|vue|svelte|astro|html]
        [--locale auto|vi|en] [--format text|json]
"""

from __future__ import annotations

import argparse
import io
import json
import re
import sys
from pathlib import Path
from typing import Any

if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding and sys.stderr.encoding.lower() != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")


IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".avif"}
EXCLUDED_SCAN_DIRS = {"node_modules", ".next", ".git", "out", "dist", "build", ".nuxt"}

VIETNAMESE_DIACRITIC_RE = re.compile(
    r"[ăâđêôơưàáạảãằắặẳẵầấậẩẫèéẹẻẽềếệểễìíịỉĩòóọỏõồốộổỗờớợởỡùúụủũừứựửữỳýỵỷỹ]",
    re.IGNORECASE,
)

VIETNAMESE_KEYWORDS = (
    "nghỉ dưỡng",
    "nghi duong",
    "kiến trúc",
    "kien truc",
    "biệt thự",
    "biet thu",
    "khoáng nóng",
    "khoang nong",
    "cửa hàng",
    "cua hang",
    "quản trị",
    "quan tri",
    "bảng giá",
    "bang gia",
    "trang chủ",
    "trang chu",
    "lưu trú",
    "bệnh viện",
    "hành chính",
    "tiếng việt",
    "vietnamese",
)

ARCHETYPES: dict[str, dict[str, Any]] = {
    "editorial-monograph": {
        "label": "Editorial Monograph & Quiet Luxury",
        "keywords": (
            "luxury",
            "resort",
            "hotel",
            "hospitality",
            "sanctuary",
            "spa",
            "thermal",
            "hot spring",
            "architecture",
            "architectural",
            "gallery",
            "museum",
            "fashion",
            "editorial",
            "magazine",
            "monograph",
            "kinfolk",
            "aman",
            "hoshinoya",
            "zumthor",
            "therme vals",
            "atelier",
            "fine dining",
            "tea",
            "spirits",
            "perfume",
            "basalt",
            "cedar",
            "villa",
            "retreat",
            "nghỉ dưỡng",
            "kiến trúc",
            "biệt thự",
            "khoáng nóng",
            "đá bazan",
            "tuyết tùng",
            "tạp chí",
            "lưu trú",
        ),
        "dials": {"variance": 6, "motion": 5, "density": 2},
        "omit_mono": True,
        "fonts": (
            "MAX 2 families: Light/Regular Optical Serif (weights 300-500, normal + italic) "
            "+ Humanist Sans (300-500). OMIT monospace font completely; set all numerals, "
            "coordinates, and rates in serif or sans with tabular-nums."
        ),
        "recommended_pairings": {
            "vi": "Cormorant Garamond (300, 400, 500; normal + italic) + Be Vietnam Pro (300, 400, 500); Mono: NONE",
            "en": "Cormorant Garamond or Newsreader (300, 400, 500; normal + italic) + Plus Jakarta Sans or Inter (300-500); Mono: NONE",
        },
        "radii": "0px-2px (rounded-none). ZERO rounded-full pills in headers, hero CTAs, toggles, or forms.",
        "controls": (
            "Over hero photography prefer a whisper-light bottom hairline rail with uppercase text links "
            "(min-h-11 transparent hit target) + micro-arrow (↘ / →) over heavy opaque block buttons; "
            "cap mobile header (<640px) at <=3 items; keep - / + steppers unboxed along a single bottom hairline."
        ),
        "surfaces_and_forms": (
            "Borderless stone/paper canvas (--shadow: none). Use 1px hairlines sparingly as major datum lines. "
            "Format item metadata on ONE quiet inline middot line (max 3 data points, zero multi-column spec boxes "
            "or duplicate CTAs). Inquiry forms sit directly on open canvas with border-b bg-transparent inputs."
        ),
        "spacing_and_measure": (
            "Gallery airy: 112-168px desktop section padding (py-28 sm:py-36 lg:py-44), max-w-[1440px] container. "
            "Enforce single-idea spreads (35%-45% negative space); cap colored/italic display emphasis at 1-2 focal "
            "headings per page and keep remaining H2/H3 headings calm monochrome Roman."
        ),
        "motion_and_texture": (
            "Meditative tempo: 600-950ms cubic-bezier(0.22, 1, 0.36, 1) atmospheric/photo dissolves, "
            "260-350ms hairline hover draws (no rubbery 110ms scale(0.985) pill bounce). "
            "Optional 2%-3% fixed pointer-events-none SVG feTurbulence mineral/paper grain."
        ),
        "palette_hint": "Basalt & cedar / limestone paper (#F4F1EA / #ECE7DC / #181917, accent #8C6239) or sunlit travertine plaster (#F6F3EC / #EAE4D8 / #1B1916, accent #7B5233).",
        "traps": [
            "Do NOT import IBM Plex Mono / JetBrains Mono or put rounded-full pills / shadow-boxed form cards on an editorial canvas.",
            "Do NOT repeat the same 2-tone Roman+Italic heading split on every H2 — cap colored/italic emphasis at 1-2 headings per page.",
            "Do NOT over-stuff spreads (>1 focal gesture, multi-row bordered spec grids, duplicate CTAs, or >3 items in <640px mobile header).",
            "Do NOT repeat the same photograph in consecutive sections or blend 2 different photos via an opacity slider.",
        ],
    },
    "modern-saas": {
        "label": "Precision Product & Modern SaaS",
        "keywords": (
            "saas",
            "ai",
            "agent",
            "workflow",
            "platform",
            "developer",
            "api",
            "sdk",
            "cloud",
            "devtool",
            "fintech",
            "startup",
            "productivity",
            "b2b",
            "orchestration",
            "pipeline",
            "automation",
            "pulseflow",
            "workspace",
            "tự động hóa",
            "nền tảng",
        ),
        "dials": {"variance": 7, "motion": 6, "density": 4},
        "omit_mono": False,
        "fonts": (
            "2-3 families: Geometric/Grotesque Display + crisp UI Sans + Monospace STRICTLY "
            "for real code, CLI snippets, JSON payloads, hashes, and telemetry."
        ),
        "recommended_pairings": {
            "vi": "Bricolage Grotesque or Sora (600-700) + Be Vietnam Pro (400-600) + JetBrains Mono (code/telemetry only)",
            "en": "Sora or Bricolage Grotesque (600-700) + IBM Plex Sans or Be Vietnam Pro (400-600) + JetBrains Mono (code/telemetry only)",
        },
        "radii": "8px-14px concentric (R_inner = max(0, R_outer - padding)). Keep badges restrained.",
        "controls": (
            "High-contrast primary button + bordered secondary action (stack w-full sm:w-auto "
            "below 480px so multi-word labels never wrap onto 2 cramped lines); tactile 120-160ms press (scale(0.985))."
        ),
        "surfaces_and_forms": (
            "Four-tier tonal depth + 1px alpha hairlines. Avoid monotonous top-to-bottom gloomy "
            "dark-grey walls unless dark-first is requested: prefer crisp daylight stone/chalk OR "
            "high-contrast dual-surface chapter pacing (light narrative chapters + one dramatic dark interactive product stage)."
        ),
        "spacing_and_measure": (
            "80-112px desktop section padding, max-w-[1320px-1380px]. Pair hero interactive "
            "product preview with a simultaneous multi-cell Bento/architecture showcase + ecosystem/trust proof "
            "(do not hide all capabilities behind tabs)."
        ),
        "motion_and_texture": (
            "Crisp interruptible 150-220ms cubic-bezier(0.16, 1, 0.3, 1) state switches; "
            "overflow-x-auto inside min-w-0 wrappers on all code/JSON panels."
        ),
        "palette_hint": "Daylight product & ink stage (#F7F7F5 / #FFFFFF / #141518, accent #D94E28 or #1D56B8) paired with a focused #0D1015 dark interactive product theater.",
        "traps": [
            "Do NOT clip code blocks or JSON inspectors horizontally — wrap in min-w-0 + overflow-x-auto.",
            "Do NOT let sticky navbars bleed over scrolled headings — switch to >=85% alpha + backdrop-blur-md after 32px scroll.",
            "Do NOT paste off-topic stock photography (oceans, horses, random landscapes) on technical modules.",
            "Stack multi-word mobile hero CTAs vertically (flex-col sm:flex-row, w-full sm:w-auto) below 480px.",
        ],
    },
    "operating-console": {
        "label": "Dense Operating Console & Data Instrument",
        "keywords": (
            "dashboard",
            "admin",
            "analytics",
            "console",
            "monitor",
            "observability",
            "crm",
            "erp",
            "trading",
            "table",
            "inventory",
            "logs",
            "metrics",
            "pos",
            "backoffice",
            "telemetry",
            "quản trị",
            "bảng điều khiển",
            "báo cáo",
        ),
        "dials": {"variance": 3, "motion": 3, "density": 8},
        "omit_mono": False,
        "fonts": "2 families: High-legibility UI Sans + Tabular Monospace (tabular-nums mandatory on all metrics, axes, and table columns).",
        "recommended_pairings": {
            "vi": "Be Vietnam Pro (500-700) + IBM Plex Mono (tabular metrics/IDs)",
            "en": "Archivo or IBM Plex Sans (500-700) + IBM Plex Mono (tabular metrics/IDs)",
        },
        "radii": "6px-8px compact concentric radii; hairline 1px separation.",
        "controls": (
            "Compact 32-36px desktop toolbar controls (>=44px on touch/<768px), visible keyboard "
            "focus rings, inline filter chips, instant sort headers, slide-over detail drawers."
        ),
        "surfaces_and_forms": (
            "High data-to-chrome ratio; zero decorative shadows; tonal inset wells (--surface-sunken) "
            "+ 1px alpha hairlines; sticky table headers and explicit empty/error/loading states."
        ),
        "spacing_and_measure": "Cockpit dense: 16-28px section/card rhythm, fluid 100% or max-w-[1600px] workspace.",
        "motion_and_texture": "Instantaneous 90-140ms state updates; zero theatrical scroll-reveal delays on operating tables.",
        "palette_hint": "Cold studio (#F4F5F7 / #FFFFFF / #14161A, accent #1D56B8) or slate & signal dark (#12161C / #1A2028 / #F0F3F7, accent #6BA3FF).",
        "traps": [
            "Do NOT apply marketing hero theatrics or slow entrance animations to operating tables.",
            "Do NOT omit tabular-nums on KPIs, timestamps, or numeric table columns.",
            "Ensure wide data tables use intentional mobile priority or contained horizontal scroll with min-w-0.",
            "Never encode chart or status meaning by color alone — pair with text labels or patterns.",
        ],
    },
    "tactile-commerce": {
        "label": "Tactile Craft Commerce & Consumer Flagship",
        "keywords": (
            "ecommerce",
            "e-commerce",
            "shop",
            "store",
            "retail",
            "product",
            "coffee",
            "roastery",
            "hardware",
            "audio",
            "skincare",
            "apparel",
            "catalog",
            "cart",
            "checkout",
            "d2c",
            "merch",
            "sneaker",
            "furniture",
            "cửa hàng",
            "sản phẩm",
            "mua sắm",
        ),
        "dials": {"variance": 7, "motion": 5, "density": 4},
        "omit_mono": False,
        "fonts": "2 families (+ optional Mono strictly for SKU/batch specs): Expressive Display + Clean Sans.",
        "recommended_pairings": {
            "vi": "Literata or Bricolage Grotesque (500-700) + Be Vietnam Pro (400-500) + optional IBM Plex Mono (SKU/batch only)",
            "en": "Newsreader or Bricolage Grotesque (500-700) + Be Vietnam Pro or IBM Plex Sans (400-500)",
        },
        "radii": "2px-10px matched to the physical industrial/packaging geometry of the product.",
        "controls": (
            "Tactile swatch selectors, variant steppers, and an unmistakable quiet conversion action; "
            "cap <640px mobile header at <=3 items and never place duplicate CTAs inside one section."
        ),
        "surfaces_and_forms": (
            "Product photography or specimen owns 55%-65% of first viewport; physical packaging cues "
            "(clean hairline spec lines with max 3 inline middot points, zero generic 3-icon SaaS cards or cluttered spec boxes)."
        ),
        "spacing_and_measure": (
            "Editorial-retail: 88-128px section padding, max-w-[1360px] container; single-idea spreads "
            "with generous open plaster/paper breathing space and max 1-2 italic/accent headings per page."
        ),
        "motion_and_texture": "Silky physical 180-320ms transitions with smooth variant photography crossfades.",
        "palette_hint": "Sunlit travertine & amber (#F6F3EC / #FFFFFF / #1B1916, accent #7B5233) or Clay & kiln (#EFE6DC / #F9F4EE / #241C15, accent #8A4B2A).",
        "traps": [
            "Do NOT bury the physical product behind SaaS adjectives, cluttered multi-row spec boxes, or duplicate CTAs.",
            "Keep mobile mastheads (<640px) calm with <=3 visible items and limit italic/colored heading splits to 1-2 per page.",
            "Do NOT use pinched nested radii (enforce R_inner = max(0, R_outer - padding)).",
            "Do NOT repeat identical product shots back-to-back across adjacent sections.",
        ],
    },
    "kinetic-exhibition": {
        "label": "Kinetic & Spatial Exhibition",
        "keywords": (
            "exhibition",
            "creative studio",
            "portfolio",
            "agency",
            "webgl",
            "canvas",
            "shader",
            "festival",
            "interactive story",
            "3d",
            "kinetic",
            "showcase",
            "awwwards",
            "experimental",
            "triển lãm",
            "hiệu ứng",
            "hiệu ứng bố cục",
            "bố cục sáng tạo",
            "cuộn ngang",
            "scroll choreography",
            "studio sáng tạo",
        ),
        "dials": {"variance": 9, "motion": 8, "density": 3},
        "omit_mono": False,
        "fonts": "MAX 2 primary families: Bold/Sculpted Display (clamp(3rem, 7vw, 6.8rem)) + clean Sans (omit monospace unless genuine archival/technical serial codes earn it).",
        "recommended_pairings": {
            "vi": "Cormorant Garamond (300-500 normal+italic) or Bricolage Grotesque (500-700) + Be Vietnam Pro (300-500); optional tabular serif/sans for serial codes",
            "en": "Cormorant Garamond or Archivo (300-700) + IBM Plex Sans or Be Vietnam Pro (300-500)",
        },
        "radii": "0px architectural framing or bold geometric contrast (zero rounded-full SaaS pill clutter).",
        "controls": "Direct pointer/canvas manipulation, 3-4 clean tactile optical sliders/presets, index drawer with keyboard parity; cap <640px mobile header at <=3 items.",
        "surfaces_and_forms": (
            "Break flat vertical 2-column monotony: combine >=3 native-scroll spatial layout mechanics "
            "(pinned clip-path portal split, vertical-to-horizontal scroll corridor, FLIP layoutId morphing mosaic, "
            "sticky Z-depth card peel, velocity-reactive kinetic ribbon) paired with 60fps <canvas>/SVG craft and 35%-45% calm breathing room; "
            "zero noisy dashboard telemetry boxes, zero duplicate CTAs, max 1-2 colored/italic headings per page."
        ),
        "spacing_and_measure": "Dramatic cadence: 96-160px breathing space around pinned scroll tracks (md:h-[260vh-340vh], natural stack on mobile), max-w-[1440px].",
        "motion_and_texture": (
            "Native-scroll useScroll/useTransform MotionValues (clip-path, x, scale) + useVelocity spring ribbons + magnetic CTAs; "
            "ALWAYS use overflow-x: clip (NEVER overflow-x: hidden) on html/body/ancestors so position: sticky never breaks; fail-open visibility."
        ),
        "palette_hint": "Gallery obsidian & warm prism amber (#090A0D / #12141A / #F5F2EB, warm amber #E0A96D & champagne pearl #EAE4D8) or Museum chalk & cinnabar (#F6F3EC / #1B1916, accent #9E2A2B) — NEVER cheap cyberpunk purple/cyan or acid-green DevTool chrome.",
        "traps": [
            "NEVER use overflow-x: hidden on html/body/main wrapping sticky scroll tracks — use overflow-x: clip so position: sticky works.",
            "NEVER fall back to 4 flat vertical 2-column sections — deploy >=3 spatial layout choreography mechanics (clip-path portal, horizontal scroll corridor, FLIP layoutId morph, sticky Z-depth peel).",
            "NEVER leave below-the-fold sections stuck at opacity: 0; unpin tall scroll tracks cleanly on <768px mobile and prefers-reduced-motion.",
            "Pause requestAnimationFrame offscreen via IntersectionObserver and cap DPR at 2; zero cheap neon slop or duplicate CTAs.",
        ],
    },
    "civic-trust": {
        "label": "Civic, Clinical & Trust-First Portal",
        "keywords": (
            "healthcare",
            "clinic",
            "hospital",
            "government",
            "public",
            "bank",
            "banking",
            "legal",
            "education",
            "accessibility",
            "portal",
            "insurance",
            "regulated",
            "bệnh viện",
            "phòng khám",
            "hành chính",
            "ngân hàng",
            "giáo dục",
        ),
        "dials": {"variance": 3, "motion": 2, "density": 5},
        "omit_mono": False,
        "fonts": "1-2 families: High-x-height native Sans (Be Vietnam Pro / IBM Plex Sans) with unmistakable legibility.",
        "recommended_pairings": {
            "vi": "Be Vietnam Pro (400-700) + optional IBM Plex Mono (reference numbers only)",
            "en": "IBM Plex Sans (400-700) + optional IBM Plex Mono (reference numbers only)",
        },
        "radii": "4px-8px conventional, predictable component geometry.",
        "controls": "Unambiguous verb-labeled buttons, visible radio/checkbox boundaries (>=3:1 contrast), step progress, focusable error summaries.",
        "surfaces_and_forms": "High contrast (7:1+ body target), explicit visible input borders, zero translucent text-over-photo gambles.",
        "spacing_and_measure": "Calm & scannable: 48-72px section rhythm, 60-68ch reading measure, max-w-[1120px].",
        "motion_and_texture": "Restrained 100-150ms opacity/color acknowledgment; zero parallax or decorative ambient motion.",
        "palette_hint": "Ultramarine or Chalk & forest (#F7F9FC / #FFFFFF / #111B36, accent #163B8C) with 7:1+ ink contrast.",
        "traps": [
            "Do NOT rely on placeholder-only labels or top-only errors without inline field linkage.",
            "Never put critical instructions over low-contrast photography.",
            "Maintain >=44px touch targets and full keyboard Tab/Escape focus restoration.",
            "Avoid opaque aesthetic jargon; use plain task-first labels.",
        ],
    },
}


def detect_project_context(project_dir: Path | None) -> dict[str, Any]:
    context: dict[str, Any] = {
        "project_dir": str(project_dir) if project_dir else None,
        "framework": "html",
        "tailwind_version": None,
        "design_system": None,
        "motion_package": "css",
        "motion_import": None,
        "next_static_export": False,
        "local_images": [],
    }
    if not project_dir or not project_dir.exists():
        return context

    pkg_path = project_dir / "package.json"
    if pkg_path.is_file():
        try:
            pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pkg = {}
        deps: dict[str, str] = {}
        for section in ("dependencies", "devDependencies"):
            block = pkg.get(section)
            if isinstance(block, dict):
                deps.update({str(k): str(v) for k, v in block.items()})

        if "next" in deps:
            context["framework"] = "nextjs"
        elif "astro" in deps:
            context["framework"] = "astro"
        elif "nuxt" in deps:
            context["framework"] = "nuxt"
        elif "svelte" in deps or "@sveltejs/kit" in deps:
            context["framework"] = "svelte"
        elif "vue" in deps:
            context["framework"] = "vue"
        elif "react" in deps:
            context["framework"] = "react-vite" if "vite" in deps else "react"

        tw_ver = deps.get("tailwindcss", "")
        if "@tailwindcss/postcss" in deps or re.search(r"(^|[^\d])4\.", tw_ver):
            context["tailwind_version"] = "v4"
        elif tw_ver:
            context["tailwind_version"] = "v3"

        if (project_dir / "components.json").is_file() or (
            "@radix-ui/react-slot" in deps and "class-variance-authority" in deps
        ):
            context["design_system"] = "shadcn"
        elif any(k.startswith("@fluentui/") for k in deps):
            context["design_system"] = "fluent"
        elif "@mui/material" in deps:
            context["design_system"] = "mui"
        elif "@carbon/react" in deps:
            context["design_system"] = "carbon"
        elif "antd" in deps:
            context["design_system"] = "antd"

        if "framer-motion" in deps:
            context["motion_package"] = "framer-motion"
            context["motion_import"] = 'import { ... } from "framer-motion"'
        elif "motion" in deps:
            context["motion_package"] = "motion"
            context["motion_import"] = 'import { ... } from "motion/react"'
        elif "gsap" in deps:
            context["motion_package"] = "gsap"
            context["motion_import"] = 'import gsap from "gsap"'

    for cfg_name in ("next.config.mjs", "next.config.js", "next.config.ts"):
        cfg_path = project_dir / cfg_name
        if cfg_path.is_file():
            try:
                cfg_text = cfg_path.read_text(encoding="utf-8", errors="replace")
                if re.search(r"""output\s*:\s*["']export["']""", cfg_text):
                    context["next_static_export"] = True
            except OSError:
                pass

    images: list[str] = []
    for folder_name in ("public", "assets", "src/assets"):
        folder = project_dir / folder_name
        if not folder.is_dir():
            continue
        for candidate in sorted(folder.rglob("*")):
            if any(part in EXCLUDED_SCAN_DIRS for part in candidate.parts):
                continue
            if candidate.is_file() and candidate.suffix.lower() in IMAGE_EXTENSIONS:
                rel = candidate.relative_to(project_dir).as_posix()
                images.append(rel)
                if len(images) >= 40:
                    break
        if len(images) >= 40:
            break
    context["local_images"] = images
    return context


def detect_locale(query: str, requested: str) -> str:
    if requested != "auto":
        return requested
    q_lower = query.lower()
    if VIETNAMESE_DIACRITIC_RE.search(query) or any(kw in q_lower for kw in VIETNAMESE_KEYWORDS):
        return "vi"
    return "en"


def classify_archetype(query: str) -> tuple[str, dict[str, Any]]:
    q_lower = query.lower()
    scores: dict[str, int] = {}
    for name, spec in ARCHETYPES.items():
        score = 0
        for kw in spec["keywords"]:
            if " " in kw:
                if kw in q_lower:
                    score += 3
            else:
                if re.search(rf"(?<!\w){re.escape(kw)}(?!\w)", q_lower):
                    score += 2
                elif kw in q_lower and len(kw) >= 5:
                    score += 1
        scores[name] = score

    best_name = max(scores, key=lambda key: (scores[key], key == "modern-saas"))
    if scores[best_name] == 0:
        best_name = "modern-saas"

    spec = ARCHETYPES[best_name]
    dials = dict(spec["dials"])

    if any(w in q_lower for w in ("minimal", "minimalist", "calm", "quiet", "tĩnh tại", "tối giản")):
        dials["variance"] = max(2, dials["variance"] - 1)
        dials["density"] = max(1, dials["density"] - 1)
    if any(w in q_lower for w in ("bold", "awwwards", "experimental", "dramatic", "đỉnh chóp")):
        dials["variance"] = min(10, dials["variance"] + 2)
        dials["motion"] = min(10, dials["motion"] + 1)
    if any(w in q_lower for w in ("dense", "cockpit", "compact", "data-heavy")):
        dials["density"] = min(10, dials["density"] + 2)

    return best_name, {**spec, "dials": dials, "scores": scores}


def build_stack_guardrails(stack_override: str, project_ctx: dict[str, Any]) -> list[str]:
    framework = project_ctx["framework"] if stack_override == "auto" else stack_override
    rules: list[str] = []

    if framework == "nextjs":
        export_note = " (output: 'export' detected — keep images unoptimized & client state purely client-safe)" if project_ctx["next_static_export"] else ""
        rules.append(
            f"Next.js App Router{export_note}: keep app/page.tsx modular; isolate 'use client' to interactive leaves; use next/font/google with CSS variables on <html> and <Image fill priority sizes> for heroes."
        )
    elif framework in {"react-vite", "react"}:
        rules.append("React + Vite: bind semantic CSS custom properties on :root/[data-theme]; wrap motion in reduced-motion guards.")
    elif framework in {"vue", "nuxt"}:
        rules.append("Vue/Nuxt: isolate reactive interactive blocks cleanly and bind semantic CSS tokens once in global styles.")
    elif framework == "svelte":
        rules.append("Svelte/SvelteKit: pair native CSS transitions with prefers-reduced-motion guards and semantic theme custom properties.")
    elif framework == "astro":
        rules.append("Astro: ship static editorial markup by default and hydrate only interactive island components.")
    else:
        rules.append("Standalone HTML/CSS/JS: keep semantic landmarks, CSS custom properties, and dependency-free accessible controls.")

    if project_ctx["tailwind_version"] == "v4" or stack_override == "tailwind-v4":
        rules.append(
            "Tailwind CSS v4 (@import 'tailwindcss'): expose semantic tokens via @theme inline; switch fixed/sticky headers to >=85% alpha + backdrop-blur-md + bottom hairline once scrollY > 32px, with html scroll-padding-top."
        )
    if project_ctx["design_system"] == "shadcn" or stack_override == "shadcn":
        rules.append(
            "shadcn/ui detected: re-tokenize --radius, --background, --card, --border, and --primary to match the locked archetype (0rem for editorial-monograph; concentric 0.625-0.875rem for modern-saas)."
        )
    if project_ctx["motion_import"]:
        rules.append(
            f"Animation package detected ({project_ctx['motion_package']}): use `{project_ctx['motion_import']}` (do NOT import mismatched package paths); gate continuous motion with useReducedMotion()."
        )

    rules.append(
        "Universal responsive discipline: wrap <pre>/<code>/JSON panels in min-w-0 + overflow-x-auto; stack multi-word hero CTA buttons vertically below 480px (flex-col sm:flex-row)."
    )
    return rules


def generate_blueprint(
    query: str,
    project_dir: Path | None = None,
    stack: str = "auto",
    locale: str = "auto",
) -> dict[str, Any]:
    project_ctx = detect_project_context(project_dir)
    resolved_locale = detect_locale(query, locale)
    archetype_id, spec = classify_archetype(query)

    has_photos = bool(project_ctx["local_images"]) or any(
        token in query.lower() for token in ("photo", "photography", "image", "ảnh", "nhiếp ảnh", "gallery")
    )

    if has_photos:
        media_directive = (
            "PHOTOGRAPHY PRESENT: Visually inspect every local image first (focal subject, bright mist/sky zones, color temperature). "
            "Allocate a page-wide storyboard with ZERO back-to-back photo repetition; compose at least one overlapping passe-partout "
            "diptych collage (data-overlap-owner, sm:-mt-24 sm:border-[10px] sm:border-[var(--surface)]); place mid-page narrative "
            "captions OUTSIDE/BELOW cinema frames; use discrete single-scene crossfades (never muddy 2-photo opacity sliders)."
        )
    else:
        media_directive = (
            "NO LOCAL PHOTOS DETECTED: Construct one domain-authentic interactive code-native centerpiece "
            "(operable workspace, live SVG telemetry/instrument, or procedural Canvas) — NEVER empty div mockups or off-topic stock photos."
        )

    vi_note = None
    if resolved_locale == "vi":
        vi_note = (
            "Vietnamese Typography: load verified `vietnamese` subset (e.g. Cormorant Garamond 300-500 normal+italic, "
            "Newsreader, Literata, Bricolage Grotesque, Be Vietnam Pro). Keep display line-height 1.08-1.20 tested free "
            "of stacked tone-mark collision; add whitespace-nowrap on short chapter tokens ('Chương I') so mobile never wraps awkwardly."
        )

    return {
        "query": query,
        "archetype": archetype_id,
        "archetype_label": spec["label"],
        "locale": resolved_locale,
        "dials": spec["dials"],
        "omit_mono": spec["omit_mono"],
        "project_context": project_ctx,
        "morphology": {
            "fonts": spec["fonts"],
            "recommended_pairing": spec["recommended_pairings"][resolved_locale],
            "radii": spec["radii"],
            "controls": spec["controls"],
            "surfaces_and_forms": spec["surfaces_and_forms"],
            "spacing_and_measure": spec["spacing_and_measure"],
            "motion_and_texture": spec["motion_and_texture"],
            "palette_hint": spec["palette_hint"],
        },
        "media_directive": media_directive,
        "vietnamese_typography": vi_note,
        "stack_guardrails": build_stack_guardrails(stack, project_ctx),
        "avoid": spec["traps"],
    }


def format_text(bp: dict[str, Any]) -> str:
    ctx = bp["project_context"]
    dials = bp["dials"]
    m = bp["morphology"]
    stack_parts = [ctx["framework"]]
    if ctx["tailwind_version"]:
        stack_parts.append(f"tailwind-{ctx['tailwind_version']}")
    if ctx["design_system"]:
        stack_parts.append(ctx["design_system"])
    if ctx["motion_package"] != "css":
        stack_parts.append(ctx["motion_package"])

    img_summary = (
        f"{len(ctx['local_images'])} local image(s): {', '.join(ctx['local_images'][:8])}"
        + (" ..." if len(ctx["local_images"]) > 8 else "")
        if ctx["local_images"]
        else "none detected"
    )

    lines = [
        f"=== FRONTEND-CRAFT BLUEPRINT: {bp['archetype']} ({bp['archetype_label']}) ===",
        f"Dials: VARIANCE={dials['variance']}/10 | MOTION={dials['motion']}/10 | DENSITY={dials['density']}/10 | Locale={bp['locale']}",
        f"Stack: {' + '.join(stack_parts)} | Local media: {img_summary}",
        "",
        "[MORPHOLOGY CONTRACT]",
        f"- Fonts: {m['fonts']}",
        f"- Pairing: {m['recommended_pairing']}",
        f"- Radii: {m['radii']}",
        f"- Controls: {m['controls']}",
        f"- Surfaces & Forms: {m['surfaces_and_forms']}",
        f"- Spacing & Measure: {m['spacing_and_measure']}",
        f"- Motion & Texture: {m['motion_and_texture']}",
        f"- Palette Direction: {m['palette_hint']}",
        "",
        "[MEDIA & CENTERPIECE]",
        f"- {bp['media_directive']}",
    ]
    if bp["vietnamese_typography"]:
        lines.extend(["", "[VIETNAMESE SCRIPT SAFETY]", f"- {bp['vietnamese_typography']}"])
    lines.extend(["", "[STACK GUARDRAILS]"])
    for rule in bp["stack_guardrails"]:
        lines.append(f"- {rule}")
    lines.extend(["", "[FAILURE TRAPS TO AVOID]"])
    for trap in bp["avoid"]:
        lines.append(f"- {trap}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Resolve visual morphology archetype, design dials, and stack guardrails for frontend-craft."
    )
    parser.add_argument("query", help="Brief summary, domain, and aesthetic keywords")
    parser.add_argument("--project-dir", default=None, help="Optional workspace directory for stack & asset auto-detection")
    parser.add_argument(
        "--stack",
        default="auto",
        choices=("auto", "nextjs", "react-vite", "tailwind-v4", "shadcn", "vue", "svelte", "astro", "html"),
    )
    parser.add_argument("--locale", default="auto", choices=("auto", "vi", "en"))
    parser.add_argument("--format", default="text", choices=("text", "json"))
    args = parser.parse_args()

    project_dir = Path(args.project_dir).expanduser().resolve() if args.project_dir else None
    blueprint = generate_blueprint(args.query, project_dir=project_dir, stack=args.stack, locale=args.locale)

    if args.format == "json":
        print(json.dumps(blueprint, ensure_ascii=False, indent=2))
    else:
        print(format_text(blueprint))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
