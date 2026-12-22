/* Local KaTeX enhancement: readable source fallback; no data collection. */
(() => {
  const options = {throwOnError: true, trust: false, strict: "warn", maxExpand: 1000, maxSize: 20, output: "htmlAndMathml"};
  if (!window.katex) return;
  document.querySelectorAll('[data-ebr-math]').forEach(el => {
    const temp = document.createElement('span');
    try {
      katex.render(el.dataset.ebrMath, temp, {...options, displayMode: el.dataset.ebrDisplay === 'true'});
      el.replaceChildren(...temp.childNodes);
      el.dataset.ebrRendered = 'true';
    } catch (err) {
      console.warn('EBR math: source retained', err);
    }
  });
  if (typeof window.renderMathInElement === 'function') {
    document.querySelectorAll('[data-ebr-auto-math]').forEach(el => {
      renderMathInElement(el, {...options, throwOnError: false,
        delimiters:[{left:"\\[",right:"\\]",display:true},{left:"\\(",right:"\\)",display:false},{left:"$$",right:"$$",display:true}],
        ignoredTags:['script','noscript','style','textarea','pre','code','svg'],
        ignoredClasses:['ebr-math','katex']});
    });
  }
})();
