/* Contents list for long articles. tools/build-ebr.py adds this file only to pages that need it. */
(function () {
  var bn = document.documentElement.lang === 'bn';
  var main = document.querySelector('main') || document.querySelector('article') || document.body;
  var heads = [].filter.call(main.querySelectorAll('h2'), function (h) {
    return h.textContent.trim() && h.offsetParent && !h.closest('nav,aside,details,.ebr-foot,.ebr-bar');
  });
  if (heads.length < 4) return;
  var box = document.createElement('details'), top = document.createElement('summary'), list = document.createElement('ul');
  box.className = 'ebr-contents';
  top.textContent = bn ? 'এই লেখায় যা আছে' : 'In this article';
  heads.forEach(function (h, i) {
    var target = h.id ? h : h.closest('section[id]');
    if (!target || (target !== h && target.querySelector('h2') !== h)) { h.id = 'part-' + (i + 1); target = h; }
    var li = document.createElement('li'), a = document.createElement('a');
    a.href = '#' + target.id;
    a.textContent = h.textContent.trim().replace(/\s+/g, ' ');
    li.append(a);
    list.append(li);
  });
  box.append(top, list);
  /* Sit above the first section, not inside its heading group. */
  var at = heads[0];
  while (at.parentElement !== main && at.parentElement.tagName !== 'ARTICLE' && at.parentElement.firstElementChild === at) at = at.parentElement;
  /* When a long introduction comes first, sit right under the title block instead. */
  var title = main.querySelector('h1'), block = title && title.closest('header');
  if (title && at.getBoundingClientRect().top - title.getBoundingClientRect().top > 1200) {
    if (block && main.contains(block)) block.after(box);
    else if (title.parentElement.tagName === 'ARTICLE' || title.parentElement === main) title.after(box);
    else title.parentElement.after(box);
  } else at.before(box);
  if (/^#part-\d+$/.test(location.hash)) { var go = document.getElementById(location.hash.slice(1)); if (go) go.scrollIntoView(); }
})();
