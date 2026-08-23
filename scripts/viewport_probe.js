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
    clippedFocusedElements: clippedFocus,
  };

  return result;
})();
