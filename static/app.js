(() => {
  'use strict';

  const STORAGE_KEY = 'nekotrip-theme';
  const ALLOWED = new Set(['light', 'dark']);
  const root = document.documentElement;
  const toggle = document.querySelector('.theme-toggle');
  const darkQuery = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;

  function loadTheme() {
    try {
      const value = window.localStorage.getItem(STORAGE_KEY);
      return ALLOWED.has(value) ? value : null;
    } catch {
      return null;
    }
  }

  function applyTheme(theme) {
    const resolved = ALLOWED.has(theme) ? theme : 'light';
    root.setAttribute('data-theme', resolved);
    if (toggle) {
      const isDark = resolved === 'dark';
      toggle.setAttribute('aria-pressed', String(isDark));
      toggle.setAttribute('aria-label', isDark ? 'Switch to light mode' : 'Switch to dark mode');
    }
  }

  applyTheme(loadTheme() || (darkQuery && darkQuery.matches ? 'dark' : 'light'));

  if (toggle) {
    toggle.addEventListener('click', () => {
      const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      applyTheme(next);
      try {
        window.localStorage.setItem(STORAGE_KEY, next);
      } catch {
        // Ignore storage errors under strict sandbox settings.
      }
    });
  }

  const phraseInput = document.querySelector('input[name="text"]');
  if (phraseInput) {
    document.querySelectorAll('[data-phrase]').forEach((chip) => {
      chip.addEventListener('click', () => {
        phraseInput.value = chip.getAttribute('data-phrase') || '';
        phraseInput.focus();
      });
    });
  }
})();
