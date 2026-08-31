(() => {
  const visualWidth = Math.round(window.visualViewport?.width ?? window.innerWidth);
  const layoutWidth = window.innerWidth;
  const root = document.documentElement;
  const documentWidth = Math.max(root.scrollWidth, document.body?.scrollWidth ?? 0);
  const tolerance = 1;

  const overflowers = [...document.querySelectorAll("body *")]
    .map((element) => {
      const rect = element.getBoundingClientRect();
      const style = getComputedStyle(element);
      return {
        element,
        tag: element.tagName.toLowerCase(),
        id: element.id || null,
        classes: [...element.classList].slice(0, 4),
        left: Math.round(rect.left),
        right: Math.round(rect.right),
        width: Math.round(rect.width),
        position: style.position,
        overflowX: style.overflowX,
      };
    })
    .filter((item) => item.width > 0 && (item.left < -tolerance || item.right > visualWidth + tolerance))
    .sort((a, b) => Math.max(b.right - visualWidth, -b.left) - Math.max(a.right - visualWidth, -a.left))
    .slice(0, 30);

  const describe = (element) => ({
    tag: element.tagName.toLowerCase(),
    id: element.id || null,
    classes: [...element.classList].slice(0, 4),
  });

  const isHiddenFromUsers = (element) =>
    element.closest("[aria-hidden='true'], [hidden], [inert]") !== null;

  const meaningfulSelector = [
    "a[href]", "button", "input", "select", "textarea", "label",
    "h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "dt", "dd",
    "[role='button']", "[role='link']", "[role='tab']", "[aria-live]",
  ].join(",");

  const meaningfulElements = [...document.querySelectorAll(meaningfulSelector)]
    .map((element) => ({ element, rect: element.getBoundingClientRect(), style: getComputedStyle(element) }))
    .filter(({ element, rect, style }) =>
      !isHiddenFromUsers(element) &&
      style.display !== "none" &&
      style.visibility !== "hidden" &&
      Number.parseFloat(style.opacity) > 0.01 &&
      rect.width > 4 &&
      rect.height > 4
    );

  const pageRegions = [...document.querySelectorAll("body > header, body > footer, main > header, main > section, main > footer")]
    .map((element) => {
      const rect = element.getBoundingClientRect();
      return {
        element,
        rect,
        leftInset: rect.left,
        rightInset: visualWidth - rect.right,
      };
    })
    .filter(({ rect }) => rect.width > 0 && rect.height > 0);

  const boundedContainerMisalignments = pageRegions
    .filter(({ rect, leftInset, rightInset }) =>
      rect.width < visualWidth - 24 &&
      leftInset >= -tolerance &&
      rightInset >= -tolerance &&
      Math.abs(leftInset - rightInset) > 2
    )
    .map(({ element, rect, leftInset, rightInset }) => ({
      ...describe(element),
      width: Math.round(rect.width),
      leftInset: Math.round(leftInset),
      rightInset: Math.round(rightInset),
      insetDifference: Math.round(Math.abs(leftInset - rightInset)),
    }));

  const collisionSuspects = [];
  for (const parent of document.querySelectorAll("main, main *, body > header, body > footer")) {
    const children = [...parent.children]
      .map((element) => ({ element, rect: element.getBoundingClientRect(), style: getComputedStyle(element) }))
      .filter(({ rect, style }) => style.display !== "none" && style.visibility !== "hidden" && rect.width > 24 && rect.height > 24);
    for (let first = 0; first < children.length; first += 1) {
      for (let second = first + 1; second < children.length; second += 1) {
        const a = children[first];
        const b = children[second];
        const horizontal = Math.min(a.rect.right, b.rect.right) - Math.max(a.rect.left, b.rect.left);
        const vertical = Math.min(a.rect.bottom, b.rect.bottom) - Math.max(a.rect.top, b.rect.top);
        if (horizontal > 2 && vertical > 2) {
          collisionSuspects.push({
            parent: describe(parent),
            first: describe(a.element),
            second: describe(b.element),
            overlapWidth: Math.round(horizontal),
            overlapHeight: Math.round(vertical),
          });
          if (collisionSuspects.length >= 30) break;
        }
      }
      if (collisionSuspects.length >= 30) break;
    }
    if (collisionSuspects.length >= 30) break;
  }

  const unownedCollisionSuspects = [];
  for (let first = 0; first < meaningfulElements.length; first += 1) {
    for (let second = first + 1; second < meaningfulElements.length; second += 1) {
      const a = meaningfulElements[first];
      const b = meaningfulElements[second];
      if (a.element.contains(b.element) || b.element.contains(a.element)) continue;
      if (a.element.hasAttribute("data-probe-ignore-collision") || b.element.hasAttribute("data-probe-ignore-collision")) continue;

      const aOwner = a.element.closest("[data-overlap-owner]");
      const bOwner = b.element.closest("[data-overlap-owner]");
      if (aOwner && aOwner === bOwner) continue;

      const horizontal = Math.min(a.rect.right, b.rect.right) - Math.max(a.rect.left, b.rect.left);
      const vertical = Math.min(a.rect.bottom, b.rect.bottom) - Math.max(a.rect.top, b.rect.top);
      if (horizontal <= 3 || vertical <= 3) continue;

      const overlapArea = horizontal * vertical;
      const smallerArea = Math.min(a.rect.width * a.rect.height, b.rect.width * b.rect.height);
      const overlapShare = smallerArea > 0 ? overlapArea / smallerArea : 0;
      if (overlapShare < 0.08) continue;

      unownedCollisionSuspects.push({
        first: describe(a.element),
        second: describe(b.element),
        overlapWidth: Math.round(horizontal),
        overlapHeight: Math.round(vertical),
        overlapShare: Math.round(overlapShare * 100) / 100,
      });
      if (unownedCollisionSuspects.length >= 30) break;
    }
    if (unownedCollisionSuspects.length >= 30) break;
  }

  const clippedTextSuspects = meaningfulElements
    .map(({ element, rect, style }) => {
      const reasons = [];
      if (
        (element.scrollWidth > element.clientWidth + 2 || element.scrollHeight > element.clientHeight + 2) &&
        (
          ["hidden", "clip", "auto", "scroll"].includes(style.overflow) ||
          ["hidden", "clip"].includes(style.overflowX) ||
          ["hidden", "clip"].includes(style.overflowY)
        )
      ) reasons.push("self-clipped");

      let clippingAncestor = element.parentElement;
      while (clippingAncestor && clippingAncestor !== document.documentElement) {
        const ancestorStyle = getComputedStyle(clippingAncestor);
        const clipsX = ["hidden", "clip", "auto", "scroll"].includes(ancestorStyle.overflowX);
        const clipsY = ["hidden", "clip", "auto", "scroll"].includes(ancestorStyle.overflowY);
        if (clipsX || clipsY) {
          const ancestorRect = clippingAncestor.getBoundingClientRect();
          if (clipsX && (rect.left < ancestorRect.left - 2 || rect.right > ancestorRect.right + 2)) reasons.push("ancestor-clips-x");
          if (clipsY && (rect.top < ancestorRect.top - 2 || rect.bottom > ancestorRect.bottom + 2)) reasons.push("ancestor-clips-y");
          if (reasons.length > 0) break;
        }
        clippingAncestor = clippingAncestor.parentElement;
      }

      return { element, rect, reasons, clippingAncestor };
    })
    .filter(({ reasons }) => reasons.length > 0)
    .map(({ element, rect, reasons, clippingAncestor }) => ({
      ...describe(element),
      text: element.textContent.trim().slice(0, 100),
      reasons: [...new Set(reasons)],
      width: Math.round(rect.width),
      height: Math.round(rect.height),
      clippingAncestor: clippingAncestor ? describe(clippingAncestor) : null,
    }))
    .slice(0, 30);

  const hiddenContentSuspects = [...document.querySelectorAll("main section, main article, main form, main [role='region'], main [class*='reveal']")]
    .map((element) => ({ element, rect: element.getBoundingClientRect(), style: getComputedStyle(element) }))
    .filter(({ element, rect, style }) =>
      rect.width > 100 &&
      rect.height > 60 &&
      (Number.parseFloat(style.opacity) < 0.01 || style.visibility === "hidden") &&
      (element.textContent?.trim().length ?? 0) > 20
    )
    .map(({ element, rect, style }) => ({
      ...describe(element),
      width: Math.round(rect.width),
      height: Math.round(rect.height),
      opacity: style.opacity,
      visibility: style.visibility,
    }))
    .slice(0, 30);

  const visibleImages = [...document.images]
    .map((element) => ({ element, rect: element.getBoundingClientRect(), style: getComputedStyle(element) }))
    .filter(({ rect, style }) => rect.width > 0 && rect.height > 0 && style.display !== "none" && style.visibility !== "hidden");

  const imageSizingSuspects = visibleImages
    .map(({ element, rect, style }) => {
      const reasons = [];
      const naturalWidth = element.naturalWidth;
      const naturalHeight = element.naturalHeight;
      const naturalRatio = naturalWidth > 0 && naturalHeight > 0 ? naturalWidth / naturalHeight : 0;
      const renderedRatio = rect.width / rect.height;
      const ratioDifference = naturalRatio > 0
        ? Math.max(renderedRatio / naturalRatio, naturalRatio / renderedRatio)
        : 1;

      if (element.complete && naturalWidth === 0) reasons.push("failed-media");
      if (naturalRatio > 0 && style.objectFit === "fill" && ratioDifference > 1.04) reasons.push("stretched-ratio");
      if (naturalRatio > 0 && style.objectFit === "cover" && ratioDifference > 2.1) reasons.push("severe-cover-crop");
      if (naturalWidth > 0 && rect.width * window.devicePixelRatio > naturalWidth * 2.25) reasons.push("heavy-upscale");
      if (rect.width > visualWidth * 0.9 && rect.height > window.innerHeight * 1.6) reasons.push("viewport-dominating-media");

      return {
        element,
        reasons,
        renderedWidth: Math.round(rect.width),
        renderedHeight: Math.round(rect.height),
        naturalWidth,
        naturalHeight,
        objectFit: style.objectFit,
        ratioDifference: Math.round(ratioDifference * 100) / 100,
      };
    })
    .filter(({ reasons }) => reasons.length > 0)
    .map(({ element, ...item }) => ({ ...describe(element), ...item }))
    .slice(0, 30);

  const smallSvgTextSuspects = [...document.querySelectorAll("svg text")]
    .map((element) => ({ element, rect: element.getBoundingClientRect(), style: getComputedStyle(element) }))
    .filter(({ element, rect, style }) =>
      element.textContent?.trim() &&
      rect.width > 0 &&
      rect.height > 0 &&
      rect.height < 9 &&
      style.display !== "none" &&
      style.visibility !== "hidden"
    )
    .map(({ element, rect, style }) => ({
      ...describe(element),
      text: element.textContent.trim().slice(0, 80),
      renderedHeight: Math.round(rect.height * 10) / 10,
      declaredFontSize: style.fontSize,
      owner: element.ownerSVGElement ? describe(element.ownerSVGElement) : null,
    }))
    .slice(0, 30);

  const chartSizingSuspects = [...document.querySelectorAll("main svg, main canvas")]
    .map((element) => {
      const rect = element.getBoundingClientRect();
      const owner = element.parentElement?.closest("[role='img'], figure, [class*='chart']") ?? element.parentElement;
      const ownerRect = owner?.getBoundingClientRect();
      const viewBoxWidth = element instanceof SVGSVGElement ? element.viewBox.baseVal.width : element.width;
      return { element, rect, owner, ownerRect, viewBoxWidth };
    })
    .filter(({ rect, ownerRect, viewBoxWidth }) =>
      viewBoxWidth >= 200 &&
      ownerRect &&
      ownerRect.width >= 160 &&
      rect.width > 0 &&
      (rect.width < ownerRect.width * 0.55 || rect.height < 60)
    )
    .map(({ element, rect, owner, ownerRect, viewBoxWidth }) => ({
      ...describe(element),
      renderedWidth: Math.round(rect.width),
      renderedHeight: Math.round(rect.height),
      owner: owner ? describe(owner) : null,
      ownerWidth: Math.round(ownerRect.width),
      widthShare: Math.round((rect.width / ownerRect.width) * 100) / 100,
      viewBoxWidth,
    }))
    .slice(0, 30);

  const clippedFocus = [...document.querySelectorAll(":focus")]
    .map((element) => ({ element, rect: element.getBoundingClientRect() }))
    .filter(({ rect }) => rect.left < 0 || rect.right > visualWidth || rect.top < 0 || rect.bottom > window.innerHeight)
    .length;

  const result = {
    viewport: {
      visualWidth,
      layoutWidth,
      innerHeight: window.innerHeight,
      devicePixelRatio: window.devicePixelRatio,
    },
    documentWidth,
    horizontalOverflow: documentWidth > visualWidth + tolerance,
    overflowAmount: Math.max(0, documentWidth - visualWidth),
    overflowingElements: overflowers.map(({ element, ...item }) => item),
    pageLevelRegions: pageRegions.map(({ element, rect, leftInset, rightInset }) => ({
      ...describe(element),
      width: Math.round(rect.width),
      leftInset: Math.round(leftInset),
      rightInset: Math.round(rightInset),
    })),
    boundedContainerMisalignments,
    collisionSuspects,
    unownedCollisionSuspects,
    clippedTextSuspects,
    hiddenContentSuspects,
    imagesInspected: visibleImages.length,
    imageSizingSuspects,
    smallSvgTextSuspects,
    chartSizingSuspects,
    clippedFocusedElements: clippedFocus,
  };

  return result;
})();
