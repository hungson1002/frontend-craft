/* frontend-craft rendered audit.
 *
 * Runs inside a rendered page, like viewport_probe.js: evaluate this file in the
 * page context and read the returned object. It measures what source reading
 * cannot: real contrast against the real background, real target sizes, real
 * heading order, real text overflow.
 *
 * Usage (browser console or an agent's page evaluator):
 *   const r = eval(await (await fetch('/render_audit.js')).text());
 *
 * `ok` is false when contrast, tap targets, heading order, or text overflow
 * have findings. Typography notes and copy notes are advisory and never flip
 * `ok`.
 */
(() => {
  const root = document.documentElement;

  const parseColor = (value) => {
    const match = String(value || "").match(/rgba?\(([^)]+)\)/i);
    if (!match) return null;
    const parts = match[1]
      .split(/[\s,/]+/)
      .filter(Boolean)
      .map(Number);
    if (parts.length < 3 || parts.some((n) => Number.isNaN(n))) return null;
    return { r: parts[0], g: parts[1], b: parts[2], a: parts.length > 3 ? parts[3] : 1 };
  };

  const blend = (top, bottom) => {
    const a = top.a + bottom.a * (1 - top.a);
    if (a <= 0) return { r: 0, g: 0, b: 0, a: 0 };
    const mix = (t, b) => (t * top.a + b * bottom.a * (1 - top.a)) / a;
    return { r: mix(top.r, bottom.r), g: mix(top.g, bottom.g), b: mix(top.b, bottom.b), a };
  };

  const luminance = ({ r, g, b }) => {
    const channel = (value) => {
      const c = value / 255;
      return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
    };
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b);
  };

  const ratio = (a, b) => {
    const la = luminance(a);
    const lb = luminance(b);
    return (Math.max(la, lb) + 0.05) / (Math.min(la, lb) + 0.05);
  };

  const hex = ({ r, g, b }) =>
    "#" + [r, g, b].map((v) => Math.round(v).toString(16).padStart(2, "0")).join("");

  const describe = (element) => ({
    tag: element.tagName.toLowerCase(),
    id: element.id || null,
    classes: [...element.classList].slice(0, 3),
    text: (element.textContent || "").trim().replace(/\s+/g, " ").slice(0, 48) || null,
  });

  const isVisible = (element) => {
    const style = getComputedStyle(element);
    const rect = element.getBoundingClientRect();
    return (
      style.display !== "none" &&
      style.visibility !== "hidden" &&
      Number.parseFloat(style.opacity) > 0.01 &&
      rect.width > 0 &&
      rect.height > 0
    );
  };

  const isHiddenFromUsers = (element) =>
    element.closest("[aria-hidden='true'], [hidden], [inert]") !== null;

  const effectiveBackground = (element) => {
    const layers = [];
    for (let node = element; node; node = node.parentElement) {
      const color = parseColor(getComputedStyle(node).backgroundColor);
      if (!color) continue;
      layers.push(color);
      if (color.a === 1) break;
    }
    let background = { r: 255, g: 255, b: 255, a: 1 };
    for (let index = layers.length - 1; index >= 0; index -= 1) {
      background = blend(layers[index], background);
    }
    return background;
  };

  const sitsOnImage = (element) => {
    for (let node = element; node && node !== root; node = node.parentElement) {
      const style = getComputedStyle(node);
      if (style.backgroundImage && style.backgroundImage !== "none") return true;
      const color = parseColor(style.backgroundColor);
      if (color && color.a === 1) return false;
    }
    return false;
  };

  /* ---- 1. Contrast ------------------------------------------------------ */

  const textOwners = [...document.querySelectorAll("body *")].filter((element) => {
    if (isHiddenFromUsers(element) || !isVisible(element)) return false;
    return [...element.childNodes].some(
      (node) => node.nodeType === 3 && node.textContent.trim().length > 1
    );
  });

  const contrastSuspects = [];
  let unmeasuredContrast = 0;

  for (const element of textOwners) {
    const style = getComputedStyle(element);
    const foreground = parseColor(style.color);
    if (!foreground || foreground.a < 0.05) continue;
    if (sitsOnImage(element)) {
      unmeasuredContrast += 1;
      continue;
    }
    const background = effectiveBackground(element);
    const fontSize = Number.parseFloat(style.fontSize) || 16;
    const weight = Number.parseInt(style.fontWeight, 10) || 400;
    const large = fontSize >= 24 || (fontSize >= 18.66 && weight >= 700);
    const required = large ? 3 : 4.5;
    const measured = ratio(foreground, background);
    if (measured + 0.01 < required) {
      contrastSuspects.push({
        ...describe(element),
        fontSize: Math.round(fontSize * 10) / 10,
        weight,
        ratio: Math.round(measured * 100) / 100,
        required,
        colors: `${hex(foreground)} on ${hex(background)}`,
      });
    }
  }

  contrastSuspects.sort((a, b) => a.ratio - b.ratio);

  /* ---- 2. Tap targets --------------------------------------------------- */

  const interactiveSelector = [
    "a[href]",
    "button",
    "input:not([type='hidden'])",
    "select",
    "textarea",
    "summary",
    "[role='button']",
    "[role='link']",
    "[role='tab']",
    "[role='checkbox']",
    "[role='switch']",
  ].join(",");

  const tapTargetSuspects = [];
  const undersizedTargets = [];

  for (const element of document.querySelectorAll(interactiveSelector)) {
    if (isHiddenFromUsers(element) || !isVisible(element)) continue;
    const style = getComputedStyle(element);
    if (element.tagName === "A" && style.display === "inline") {
      const proseParent = element.closest("p, li, dd, figcaption, blockquote");
      if (proseParent && (proseParent.textContent || "").trim().length > 60) continue;
    }
    const rect = element.getBoundingClientRect();
    const width = Math.round(rect.width);
    const height = Math.round(rect.height);
    const smallest = Math.min(width, height);
    if (smallest < 44) {
      const entry = { ...describe(element), width, height };
      tapTargetSuspects.push(entry);
      if (smallest < 24) undersizedTargets.push(entry);
    }
  }

  /* ---- 3. Heading structure --------------------------------------------- */

  const headingElements = [...document.querySelectorAll("h1, h2, h3, h4, h5, h6")].filter(
    (element) => isVisible(element) && !isHiddenFromUsers(element)
  );
  const headingIssues = [];
  let previous = 0;
  let h1Count = 0;
  for (const element of headingElements) {
    const level = Number(element.tagName.slice(1));
    if (level === 1) h1Count += 1;
    if (previous && level > previous + 1) {
      headingIssues.push({
        ...describe(element),
        issue: "level-jump",
        detail: `h${previous} to h${level}`,
      });
    }
    previous = level;
  }
  if (h1Count > 1) {
    headingIssues.push({ issue: "multiple-h1", detail: `${h1Count} h1 elements` });
  }
  if (h1Count === 0) {
    headingIssues.push({ issue: "missing-h1", detail: "no visible h1" });
  }

  /* ---- 4. Tiny text and text overflow ----------------------------------- */

  const tinyTextSuspects = [];
  const textOverflowSuspects = [];
  const flaggedOverflow = new Set();

  for (const element of textOwners) {
    const style = getComputedStyle(element);
    const fontSize = Number.parseFloat(style.fontSize) || 16;
    const letterSpacingPx = Number.parseFloat(style.letterSpacing) || 0;
    const isTrackedEditorialEyebrow =
      fontSize >= 10.5 &&
      style.textTransform === "uppercase" &&
      letterSpacingPx >= 1 &&
      (element.textContent || "").trim().length <= 48;
    if (fontSize < 12 && !isTrackedEditorialEyebrow) {
      tinyTextSuspects.push({ ...describe(element), fontSize: Math.round(fontSize * 10) / 10 });
    }
    const overflowX = style.overflowX;
    if (overflowX === "hidden" || overflowX === "clip") {
      const box = element.getBoundingClientRect();
      const visuallyHidden = box.width < 8 || box.height < 8;
      if (!visuallyHidden && element.scrollWidth - element.clientWidth > 1 && element.clientWidth > 0) {
        flaggedOverflow.add(element);
        textOverflowSuspects.push({
          ...describe(element),
          hiddenPixels: element.scrollWidth - element.clientWidth,
        });
      }
    }
  }

  for (const element of document.querySelectorAll("pre, code")) {
    if (flaggedOverflow.has(element) || !isVisible(element) || isHiddenFromUsers(element)) continue;
    const style = getComputedStyle(element);
    const overflowX = style.overflowX;
    if (
      (overflowX === "hidden" || overflowX === "clip") &&
      element.clientWidth > 0 &&
      element.scrollWidth - element.clientWidth > 2
    ) {
      flaggedOverflow.add(element);
      textOverflowSuspects.push({
        ...describe(element),
        hiddenPixels: element.scrollWidth - element.clientWidth,
      });
    }
  }

  /* ---- 5. Copy, type, and optical micro-craft notes (advisory) ---------- */

  const bodyText = document.body ? document.body.innerText || "" : "";
  const emDashCount = (bodyText.match(/\u2014/g) || []).length;

  const overusedFaces = [
    "inter",
    "roboto",
    "fraunces",
    "geist",
    "plus jakarta sans",
    "space grotesk",
  ];
  const displayHeading = document.querySelector("h1");
  const displayFamily = displayHeading
    ? getComputedStyle(displayHeading).fontFamily.toLowerCase()
    : "";
  const overusedDisplayFace = overusedFaces.find((face) => displayFamily.includes(face)) || null;

  let pinchedNestedRadii = 0;
  for (const element of document.querySelectorAll("main *, body > header *, body > footer *")) {
    if (!isVisible(element) || isHiddenFromUsers(element) || !element.parentElement) continue;
    const childStyle = getComputedStyle(element);
    const parentStyle = getComputedStyle(element.parentElement);
    const rChild = Number.parseFloat(childStyle.borderTopLeftRadius) || 0;
    const rParent = Number.parseFloat(parentStyle.borderTopLeftRadius) || 0;
    const pad = Math.min(
      Number.parseFloat(parentStyle.paddingTop) || 0,
      Number.parseFloat(parentStyle.paddingLeft) || 0
    );
    const childBox = element.getBoundingClientRect();
    const parentBox = element.parentElement.getBoundingClientRect();
    const isFullInsetCard =
      rParent >= 12 &&
      rChild >= 12 &&
      pad >= 6 &&
      rChild < 999 &&
      rParent < 999 &&
      childBox.width > parentBox.width * 0.72 &&
      rChild > rParent - pad + 4;
    if (isFullInsetCard) {
      pinchedNestedRadii += 1;
    }
  }

  const notes = [];
  if (emDashCount >= 8) {
    notes.push(`Em-dash count in visible copy: ${emDashCount}. Trim repeated em-dash sentence chains.`);
  }
  if (overusedDisplayFace) {
    notes.push(
      `Display face "${overusedDisplayFace}" is on the overused list. Intentional? Then keep it; otherwise pick a face with character.`
    );
  }
  if (pinchedNestedRadii > 0) {
    notes.push(
      `${pinchedNestedRadii} nested rounded container(s) exceed concentric radius (R_inner > R_outer - padding), causing pinched corners.`
    );
  }
  if (unmeasuredContrast) {
    notes.push(
      `${unmeasuredContrast} text block(s) sit on an image or gradient; contrast was not measured there and needs a manual check.`
    );
  }

  const checks = {
    contrast: contrastSuspects.length,
    tapTargetsUnder44: tapTargetSuspects.length,
    tapTargetsUnder24: undersizedTargets.length,
    headingIssues: headingIssues.length,
    tinyText: tinyTextSuspects.length,
    textOverflow: textOverflowSuspects.length,
  };

  return {
    viewport: {
      width: Math.round(window.visualViewport?.width ?? window.innerWidth),
      height: window.innerHeight,
      devicePixelRatio: window.devicePixelRatio,
    },
    checks,
    ok:
      checks.contrast === 0 &&
      checks.tapTargetsUnder24 === 0 &&
      checks.headingIssues === 0 &&
      checks.textOverflow === 0,
    contrastSuspects: contrastSuspects.slice(0, 25),
    tapTargetSuspects: tapTargetSuspects.slice(0, 20),
    undersizedTargets: undersizedTargets.slice(0, 20),
    headingIssues,
    tinyTextSuspects: tinyTextSuspects.slice(0, 15),
    textOverflowSuspects: textOverflowSuspects.slice(0, 15),
    notes,
  };
})();
