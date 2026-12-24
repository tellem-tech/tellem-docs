import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import vm from 'node:vm';

class Control extends EventTarget {
  checked = false;
  focusCount = 0;
  focus() { this.focusCount += 1; }
  click() { this.dispatchEvent(new Event('click')); }
}

function pageRuntime(script, elements, location = new URL('https://docs.example/'), globals = {}) {
  const subscribers = [];
  const locationSubscribers = [];
  const documentEvents = {};
  vm.runInNewContext(readFileSync(new URL(`../overrides/js/${script}`, import.meta.url), 'utf8'), {
    document: {
      querySelector: (selector) => elements[selector],
      querySelectorAll: (selector) => elements[selector] || [],
      getElementById: (id) => elements[`#${id}`],
      addEventListener: (event, callback) => { documentEvents[event] = callback; },
      documentElement: { lang: 'ru' },
      body: { children: [] },
    },
    document$: { subscribe: (callback) => subscribers.push(callback) },
    location$: { subscribe: (callback) => locationSubscribers.push(callback) },
    Event,
    URL,
    location,
    window: new EventTarget(),
    MutationObserver: class { observe() {} },
    requestAnimationFrame: (callback) => callback(),
    ...globals,
  });
  const navigate = () => subscribers.forEach((callback) => callback());
  navigate.hashChange = () => locationSubscribers.forEach((callback) => callback());
  navigate.activateLink = (link, options = {}) => documentEvents.click({ target: { closest: () => link }, ...options });
  return navigate;
}

test('language links preserve deep paths and fragments through RU/EN round trips', () => {
  const russian = { getAttribute: () => 'ru' };
  const english = { getAttribute: () => 'en' };
  const elements = { '.tellem-language-link': [russian, english] };
  const location = new URL('https://docs.example/modules/crm/orders/#cancellation');
  const navigate = pageRuntime('accessibility.js', elements, location);
  navigate();
  assert.equal(english.href, 'https://docs.example/en/modules/crm/orders/#cancellation');
  assert.equal(english.target, '_self', 'changing language must reload translated navigation and labels');
  location.href = 'https://docs.example/modules/crm/orders/#statuses';
  navigate.hashChange();
  assert.equal(english.href, 'https://docs.example/en/modules/crm/orders/#statuses', 'a section change on the same page must update the language destination');
  location.href = english.href;
  navigate();
  assert.equal(russian.href, 'https://docs.example/modules/crm/orders/#statuses');
  location.href = 'https://docs.example/en/?q=delivery';
  navigate();
  assert.equal(russian.href, 'https://docs.example/?q=delivery');
  assert.equal(english.href, 'https://docs.example/en/?q=delivery');
  location.href = 'https://docs.example/modules/crm/orders/#payment';
  english.onclick();
  assert.equal(english.href, 'https://docs.example/en/modules/crm/orders/#payment', 'activation must also use the latest scroll-tracked fragment');
});

test('cross-language search links reload the shell while same-language and new-tab links keep their behavior', () => {
  const navigate = pageRuntime('accessibility.js', {});
  const english = new URL('https://docs.example/en/modules/crm/delivery/?h=ozon#ozon');
  navigate.activateLink(english);
  assert.equal(english.target, '_self');
  const russian = new URL('https://docs.example/modules/crm/delivery/#ozon');
  navigate.activateLink(russian);
  assert.equal(russian.target, undefined);
  const newTab = new URL(english);
  newTab.target = '_blank';
  navigate.activateLink(newTab);
  assert.equal(newTab.target, '_blank');
  const modified = new URL(english);
  navigate.activateLink(modified, { ctrlKey: true });
  assert.equal(modified.target, undefined);
});

test('modern and legacy anchors reveal the matching provider tab after loads and hash changes', () => {
  const inputs = [new Control(), new Control(), new Control(), new Control()];
  inputs.forEach((input) => input.addEventListener('click', () => {
    inputs.forEach((other) => { other.checked = other === input; });
  }));
  inputs[0].checked = true;
  const tabs = { querySelectorAll: () => inputs };
  const panels = inputs.map(() => ({ closest: () => tabs }));
  const parentElement = { children: panels };
  panels.forEach((panel) => { panel.parentElement = parentElement; });
  let scrolled = 0;
  const frames = [];
  const target = (index) => ({ closest: () => panels[index], scrollIntoView: () => { scrolled += 1; } });
  const elements = { ':target': target(0), '#ozon': target(2), '#yandex': target(1), '#_5': target(3) };
  const location = new URL('https://docs.example/modules/crm/delivery/#ozon');
  const navigate = pageRuntime('accessibility.js', elements, location, {
    requestAnimationFrame: (callback) => frames.push(callback),
  });
  const render = () => { while (frames.length) frames.shift()(); };
  navigate();
  inputs[0].click(); // Material restores its remembered tab during native mounting.
  render();
  assert.equal(inputs[2].checked, true, '#ozon on initial load must reveal the Ozon panel');
  location.hash = '#yandex';
  navigate.hashChange();
  render();
  assert.equal(inputs[1].checked, true, '#yandex on the same page must reveal Yandex');
  location.hash = '#_5';
  navigate();
  render();
  assert.equal(inputs[3].checked, true, 'legacy #_5 after instant navigation must reveal Russian Post');
  assert.equal(scrolled, 3);
  location.hash = '#%';
  navigate.hashChange();
  assert.doesNotThrow(render, 'an invalid fragment must not break navigation');
});

class Label {
  constructor(attributes) { this.attributes = attributes; }
  getAttribute(name) { return this.attributes[name] ?? null; }
  setAttribute(name, value) { this.attributes[name] = value; }
}

function searchDialog(lang) {
  const field = new Label({ 'aria-label': 'Search', placeholder: 'Search' });
  const close = new Label({ 'aria-label': 'Close search' });
  const filters = { style: { setProperty(name, value) { this[name] = value; } } };
  const status = { data: 'Loading search\u2026' };
  const root = {
    querySelector: (selector) => ({ '[aria-label="Filters"]': filters, '[role="status"]': { firstChild: status } })[selector],
    querySelectorAll: () => [field, close],
  };
  const translations = {
    'search.result.none': 'Совпадений не найдено',
    'search.result.one': 'Найдено 1 совпадение',
    'search.result.other': 'Найдено совпадений: #',
  };
  const browser = new EventTarget();
  let update;
  pageRuntime('accessibility.js', {}, undefined, {
    window: browser,
    document: {
      addEventListener: () => {},
      documentElement: { lang },
      body: { children: [{}, { shadowRoot: root }] },
      querySelector: () => ({ textContent: JSON.stringify({ translations }) }),
    },
    MutationObserver: class {
      constructor(callback) { update = callback; }
      observe() {}
    },
  });
  browser.dispatchEvent(new Event('DOMContentLoaded'));
  const show = (text) => {
    status.data = text;
    update();
    return status.data;
  };
  return { field, close, filters, show };
}

test('the home search button opens the search dialog', () => {
  const search = new Control();
  let opened = 0;
  search.addEventListener('click', () => { opened += 1; });
  const navigate = pageRuntime('home.js', { '[data-md-component="search"]': search });
  const click = (matches) => navigate.activateLink(null, { target: { closest: (selector) => matches === selector } });
  click('.tellem-home-search');
  assert.equal(opened, 1);
  click('.md-content');
  assert.equal(opened, 1);
});

test('the search dialog speaks Russian on Russian pages and hides the empty filter panel', () => {
  const { field, close, filters, show } = searchDialog('ru');
  assert.equal(field.attributes['aria-label'], 'Поиск');
  assert.equal(field.attributes.placeholder, 'Поиск');
  assert.equal(close.attributes['aria-label'], 'Закрыть поиск');
  assert.equal(filters.style.display, 'none');
  assert.equal(show('Loading search\u2026'), 'Поиск загружается\u2026');
  assert.equal(show('No results'), 'Совпадений не найдено');
  assert.equal(show('1 result'), 'Найдено 1 совпадение');
  assert.equal(show('1,171 results'), 'Найдено совпадений: 1,171');
  assert.equal(show('Найдено совпадений: 5'), 'Найдено совпадений: 5', 'a translated status must stay as it is');
});

test('the search dialog keeps its English texts on English pages', () => {
  const { field, filters, show } = searchDialog('en');
  assert.equal(field.attributes['aria-label'], 'Search');
  assert.equal(filters.style.display, 'none');
  assert.equal(show('171 results'), '171 results');
});

test('Ctrl+K opens search in a Cyrillic layout and leaves the Latin one to the theme', () => {
  const browser = new EventTarget();
  const search = new Control();
  let opened = 0;
  search.addEventListener('click', () => { opened += 1; });
  pageRuntime('accessibility.js', { '[data-md-component="search"]': search }, undefined, { window: browser });
  const press = (options) => {
    const event = Object.assign(new Event('keydown', { cancelable: true }), { code: 'KeyK', ...options });
    browser.dispatchEvent(event);
    return event.defaultPrevented;
  };
  assert.equal(press({ key: 'л', ctrlKey: true }), true);
  assert.equal(press({ key: 'л', metaKey: true }), true);
  assert.equal(opened, 2);
  assert.equal(press({ key: 'k', ctrlKey: true }), false);
  assert.equal(press({ key: 'л' }), false);
  assert.equal(opened, 2);
});

test('image dialogs localize controls, focus the close button and restore the image link', () => {
  const trigger = new Control();
  trigger.isConnected = true;
  const controls = Object.fromEntries(['.gclose', '.gprev', '.gnext'].map((selector) => {
    const control = new Control();
    control.setAttribute = (name, value) => { control[name] = value; };
    return [selector, control];
  }));
  const dialog = { setAttribute: (name, value) => { dialog[name] = value; }, querySelector: (selector) => controls[selector] };
  const document = {
    addEventListener: () => {},
    activeElement: trigger,
    documentElement: { lang: 'ru' },
    querySelector: () => dialog,
  };
  const browser = new EventTarget();
  pageRuntime('accessibility.js', {}, undefined, { window: browser, document });
  const options = browser.GLightboxOptions;
  assert.equal(options.openEffect, 'none');
  options.onOpen();
  assert.equal(controls['.gclose']['aria-label'], 'Закрыть');
  assert.equal(controls['.gnext']['aria-label'], 'Следующее изображение');
  assert.equal(controls['.gclose'].focusCount, 1);
  options.onClose();
  assert.equal(trigger.focusCount, 1);
  document.documentElement.lang = 'en';
  options.onOpen();
  assert.equal(controls['.gclose']['aria-label'], 'Close');
  assert.equal(dialog['aria-label'], 'Enlarged image');
});
