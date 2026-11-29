(() => {
  const buttons = [...document.querySelectorAll('[data-filter]')];
  const cards = [...document.querySelectorAll('.story-card')];
  const search = document.querySelector('#search');
  const empty = document.querySelector('#empty-state');
  const articleLinks = [...document.querySelectorAll('[data-bn-href][data-en-href]')];
  function syncArticleLinks() {
    const edition = document.documentElement.dataset.edition || document.documentElement.lang;
    for (const link of articleLinks) link.href = edition === 'en' ? link.dataset.enHref : link.dataset.bnHref;
  }
  syncArticleLinks();
  new MutationObserver(syncArticleLinks).observe(document.documentElement, {attributes: true, attributeFilter: ['data-edition', 'lang']});
  let category = 'all';

  function updateCards() {
    const query = search.value.trim().toLocaleLowerCase();
    let visible = 0;
    for (const card of cards) {
      const categoryMatch = category === 'all' || card.dataset.category === category;
      const textMatch = !query || `${card.dataset.search} ${card.innerText}`.toLocaleLowerCase().includes(query);
      card.hidden = !(categoryMatch && textMatch);
      if (!card.hidden) visible++;
    }
    empty.hidden = visible > 0;
  }

  for (const button of buttons) {
    button.addEventListener('click', () => {
      category = button.dataset.filter;
      for (const item of buttons) {
        const active = item === button;
        item.classList.toggle('is-active', active);
        item.setAttribute('aria-pressed', String(active));
      }
      updateCards();
    });
  }
  search.addEventListener('input', updateCards);

  if (new URLSearchParams(location.search).get('lang') === 'en') {
    const title = document.querySelector('title');
    const titleObserver = new MutationObserver(() => {
      if (document.documentElement.dataset.edition === 'en') {
        applyEnglishPageMetadata();
        titleObserver.disconnect();
      }
    });
    titleObserver.observe(title, {childList: true, subtree: true, characterData: true});
    if (document.documentElement.dataset.edition === 'en') {
      applyEnglishPageMetadata();
      titleObserver.disconnect();
    }
  }

  function applyEnglishPageMetadata() {
    document.title = 'The Commons Wire | Grassroots media for working people';
    const description = 'Independent, grassroots multimedia journalism for working people. Community-led coverage, transparent verification and corrections, and reader support in development. No party endorsements, corporate funding, or PAC money.';
    document.querySelector('meta[name="description"]')?.setAttribute('content', description);
    document.querySelector('meta[property="og:title"]')?.setAttribute('content', 'The Commons Wire — news from the ground up');
    document.querySelector('meta[property="og:description"]')?.setAttribute('content', description);
    for (const link of document.querySelectorAll('a[href*="/reuse-privacy.html"], .site-policy-footer a[href*="/accessibility.html"]')) {
      link.href = link.href.replace('?lang=bn', '?lang=en');
    }
  }

  document.querySelector('#share-link').addEventListener('click', async event => {
    event.preventDefault();
    const message = document.documentElement.lang.startsWith('en')
      ? 'The Commons Wire — news from the ground up'
      : 'The Commons Wire — শ্রমজীবী মানুষের জন্য মাটি থেকে উঠে আসা সংবাদ';
    try {
      if (navigator.share) await navigator.share({title: document.title, text: message, url: location.href});
      else if (navigator.clipboard) {
        await navigator.clipboard.writeText(location.href);
        event.currentTarget.textContent = document.documentElement.lang.startsWith('en') ? 'Link copied' : 'লিংক কপি হয়েছে';
      } else location.hash = 'top';
    } catch {}
  });
})();
