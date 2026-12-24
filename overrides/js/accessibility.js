const isRussian = () => document.documentElement.lang === 'ru';

// Zensical renders the search dialog in a shadow root with English texts only.
const russianSearchLabels = {
  Search: 'Поиск',
  'Close search': 'Закрыть поиск',
  'Search results': 'Результаты поиска',
  'Loading search\u2026': 'Поиск загружается\u2026',
  'Search is unavailable. Reload the page to try again.': 'Поиск недоступен. Обновите страницу.',
};

function russianSearchStatus(text, translations) {
  if (text === 'No results') return translations['search.result.none'];
  const count = text.match(/^([\d,]+) results?$/)?.[1];
  if (!count) return russianSearchLabels[text] ?? text;
  return translations[count === '1' ? 'search.result.one' : 'search.result.other'].replace('#', count);
}

function translateSearchDialog(root, translations) {
  root.querySelectorAll('[aria-label], [placeholder]').forEach((element) => {
    ['aria-label', 'placeholder'].forEach((name) => {
      const label = russianSearchLabels[element.getAttribute(name)];
      if (label) element.setAttribute(name, label);
    });
  });
  const status = root.querySelector('[role="status"]')?.firstChild;
  if (!status?.data) return;
  const text = russianSearchStatus(status.data, translations);
  // An unconditional write would trigger the observer forever.
  if (text !== status.data) status.data = text;
}

function adaptSearchDialog() {
  const root = Array.from(document.body.children).find((element) => element.shadowRoot)?.shadowRoot;
  if (!root) return;
  const { translations } = JSON.parse(document.querySelector('#__config').textContent);
  const adapt = () => {
    // The site has no tags, so the filter panel would be empty.
    root.querySelector('[aria-label="Filters"]')?.style.setProperty('display', 'none');
    if (isRussian()) translateSearchDialog(root, translations);
  };
  adapt();
  new MutationObserver(adapt).observe(root, { subtree: true, childList: true, characterData: true });
}

function revealTabTarget() {
  // History updates can precede CSS :target during instant navigation.
  let target;
  try {
    target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
  } catch {
    return;
  }
  const panel = target?.closest('.tabbed-block');
  if (!panel) return;
  const index = Array.from(panel.parentElement.children).indexOf(panel);
  const input = panel.closest('.tabbed-set').querySelectorAll(':scope > input')[index];
  if (!input.checked) {
    input.click();
    requestAnimationFrame(() => target.scrollIntoView({ block: 'start' }));
  }
}

function updateLanguageLinks() {
  // RU lives at / and EN at /en/; language changes reload the translated shell.
  document.querySelectorAll('.tellem-language-link').forEach((link) => {
    const target = new URL(location.href);
    target.pathname = target.pathname.replace(/^\/en(?=\/|$)/, '') || '/';
    if (link.getAttribute('hreflang') === 'en') target.pathname = `/en${target.pathname}`;
    link.href = target.href;
    link.target = '_self';
    link.onclick = updateLanguageLinks;
  });
}

document.addEventListener('click', (event) => {
  const link = event.target.closest?.('a');
  if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  if (!link || link.target || link.origin !== location.origin) return;
  if (link.pathname.startsWith('/en/') !== location.pathname.startsWith('/en/')) link.target = '_self';
}, true);

location$.subscribe(() => {
  requestAnimationFrame(revealTabTarget);
  updateLanguageLinks();
});

document$.subscribe(() => {
  requestAnimationFrame(revealTabTarget);
  updateLanguageLinks();
});

let imageTrigger;

// The theme passes this object to GLightbox.
window.GLightboxOptions = {
  openEffect: 'none',
  closeEffect: 'none',
  slideEffect: 'none',
  onOpen() {
    imageTrigger = document.activeElement;
    const russian = isRussian();
    const dialog = document.querySelector('#glightbox-body');
    dialog.setAttribute('aria-label', russian ? 'Увеличенное изображение' : 'Enlarged image');
    const labels = [
      ['.gclose', russian ? 'Закрыть' : 'Close'],
      ['.gprev', russian ? 'Предыдущее изображение' : 'Previous image'],
      ['.gnext', russian ? 'Следующее изображение' : 'Next image'],
    ];
    labels.forEach(([selector, label]) => dialog.querySelector(selector).setAttribute('aria-label', label));
    dialog.querySelector('.gclose').focus();
  },
  onClose() {
    if (imageTrigger?.isConnected) imageTrigger.focus();
  },
};

window.addEventListener('DOMContentLoaded', adaptSearchDialog);

// The theme compares event.key, which is a Cyrillic letter in the Russian keyboard layout.
window.addEventListener('keydown', (event) => {
  if (!(event.ctrlKey || event.metaKey) || event.code !== 'KeyK' || event.key.toLowerCase() === 'k') return;
  event.preventDefault();
  document.querySelector('[data-md-component="search"]').click();
});
