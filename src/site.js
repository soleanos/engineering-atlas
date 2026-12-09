(() => {
  'use strict';

  const root = document.documentElement;
  const themeBtn = document.querySelector('#theme');
  const themeMeta = document.querySelector('meta[name="theme-color"]');
  const schemeMeta = document.querySelector('meta[name="color-scheme"]');
  const darkMedia = window.matchMedia('(prefers-color-scheme: dark)');
  const THEME_KEY = 'atlas-theme';

  const storage = {
    get(k) {
      try {
        return localStorage.getItem(k);
      } catch {
        return null;
      }
    },
    set(k, v) {
      try {
        localStorage.setItem(k, v);
      } catch {}
    },
    remove(k) {
      try {
        localStorage.removeItem(k);
      } catch {}
    },
  };

  function getSavedTheme() {
    const val = storage.get(THEME_KEY);
    return val === 'dark' || val === 'light' ? val : null;
  }

  function applyTheme(theme, override) {
    root.dataset.theme = theme;
    if (themeBtn) {
      themeBtn.textContent = theme === 'dark' ? '☀' : '◐';
      themeBtn.setAttribute(
        'aria-label',
        theme === 'dark' ? 'Activer le thème clair' : 'Activer le thème sombre'
      );
    }
    if (themeMeta) {
      themeMeta.setAttribute('content', theme === 'dark' ? '#081A29' : '#F3F8FC');
    }
    if (schemeMeta) {
      schemeMeta.setAttribute('content', override || 'light dark');
    }
  }

  function syncTheme() {
    const saved = getSavedTheme();
    const resolved = saved || (darkMedia.matches ? 'dark' : 'light');
    applyTheme(resolved, saved);
  }

  syncTheme();

  if (themeBtn) {
    themeBtn.addEventListener('click', () => {
      const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
      const system = darkMedia.matches ? 'dark' : 'light';
      if (next === system) {
        storage.remove(THEME_KEY);
        applyTheme(next, null);
      } else {
        storage.set(THEME_KEY, next);
        applyTheme(next, next);
      }
    });
  }

  darkMedia.addEventListener('change', () => {
    if (!getSavedTheme()) syncTheme();
  });

  window.addEventListener('storage', (e) => {
    if (e.key === THEME_KEY || e.key === null) syncTheme();
  });

  // Apparition douce des blocs au défilement (uniquement ceux hors écran)
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduceMotion && 'IntersectionObserver' in window) {
    root.classList.add('js');
    const targets = document.querySelectorAll(
      '.section-head, .index-row, .feature-lead, .feature-stack > *, .ledger-row, .rules-ledger-aside, .card, .kits-strip > *, .quote-band, .article .diagram'
    );
    const revealObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            revealObserver.unobserve(entry.target);
            const el = entry.target;
            setTimeout(() => {
              el.classList.remove('reveal', 'is-visible', 'reveal-d0', 'reveal-d1', 'reveal-d2', 'reveal-d3');
            }, 720);
          }
        });
      },
      { rootMargin: '0px 0px -8% 0px', threshold: 0.08 }
    );
    const viewH = window.innerHeight;
    targets.forEach((el, i) => {
      if (el.getBoundingClientRect().top < viewH) return;
      el.classList.add('reveal', `reveal-d${i % 4}`);
      revealObserver.observe(el);
    });
  }

  // Menu mobile
  const mobileToggle = document.querySelector('.mobile-toggle');
  const topnav = document.querySelector('.topnav');
  if (mobileToggle && topnav) {
    const closeMenu = (restoreFocus = false) => {
      topnav.classList.remove('open');
      mobileToggle.setAttribute('aria-expanded', 'false');
      if (restoreFocus) mobileToggle.focus();
    };
    mobileToggle.addEventListener('click', () => {
      const opened = topnav.classList.toggle('open');
      mobileToggle.setAttribute('aria-expanded', String(opened));
    });
    topnav.addEventListener('click', (e) => {
      if (e.target.closest('a')) closeMenu(false);
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && topnav.classList.contains('open')) {
        closeMenu(true);
      }
    });
  }

  // Filtres (library.html & rules.html) avec support ?cat=...
  const filterGroup = document.querySelector('.filters');
  if (filterGroup) {
    const countEl = document.querySelector('#filter-count');
    const isRules = location.pathname.endsWith('rules.html');

    function applyFilter(key, updateUrl) {
      const targetBtn =
        filterGroup.querySelector(`button[data-filter="${CSS.escape(key)}"]`) ||
        filterGroup.querySelector('button[data-filter="all"]');
      if (!targetBtn) return;
      const activeKey = targetBtn.dataset.filter;
      filterGroup.querySelectorAll('button').forEach((btn) => {
        btn.setAttribute('aria-pressed', String(btn === targetBtn));
      });
      document.querySelectorAll('[data-category]').forEach((card) => {
        card.hidden = activeKey !== 'all' && card.dataset.category !== activeKey;
      });
      if (countEl) {
        const visible = document.querySelectorAll('[data-category]:not([hidden])').length;
        const unit = isRules ? (visible > 1 ? 'règles' : 'règle') : (visible > 1 ? 'guides' : 'guide');
        countEl.textContent = `${visible} ${unit}`;
      }
      if (updateUrl && history.replaceState) {
        const url = new URL(location.href);
        if (activeKey === 'all') url.searchParams.delete('cat');
        else url.searchParams.set('cat', activeKey);
        history.replaceState(null, '', url.toString());
      }
    }

    filterGroup.addEventListener('click', (e) => {
      const btn = e.target.closest('button[data-filter]');
      if (btn) applyFilter(btn.dataset.filter, true);
    });

    const initialCat = new URLSearchParams(location.search).get('cat');
    if (initialCat) applyFilter(initialCat, false);
  }

  // Barre de progression de lecture (<progress> sans inline style)
  const progressBar = document.querySelector('#read-progress');
  const articleEl = document.querySelector('.article');
  if (progressBar && articleEl) {
    const updateProgress = () => {
      const rect = articleEl.getBoundingClientRect();
      const total = Math.max(1, articleEl.offsetHeight - window.innerHeight * 0.65);
      const passed = Math.max(0, -rect.top + window.innerHeight * 0.15);
      progressBar.value = Math.min(100, Math.round((passed / total) * 100));
    };
    window.addEventListener('scroll', updateProgress, { passive: true });
    window.addEventListener('resize', updateProgress, { passive: true });
    updateProgress();
  }

  // ScrollSpy sur le sommaire (.toc)
  const tocLinks = [...document.querySelectorAll('.toc a[href^="#"]')];
  if (tocLinks.length && 'IntersectionObserver' in window) {
    const headingMap = new Map();
    tocLinks.forEach((a) => {
      const target = document.getElementById(a.getAttribute('href').slice(1));
      if (target) headingMap.set(target, a);
    });
    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            tocLinks.forEach((a) => a.classList.remove('active'));
            const link = headingMap.get(entry.target);
            if (link) link.classList.add('active');
            break;
          }
        }
      },
      { rootMargin: '-95px 0px -65% 0px', threshold: 0 }
    );
    headingMap.forEach((_, heading) => observer.observe(heading));
  }

  // Coloration syntaxique sûre via DOM + bouton Copier
  const TOKEN_RE =
    /(\/\/[^\n]*|\/\*[\s\S]*?\*\/|#[^\n]*)|("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|\b(public|private|protected|final|class|interface|record|sealed|permits|extends|implements|return|if|else|switch|case|new|void|throw|try|catch|import|package|var|const|let|function|async|await|export|from|type|query|Feature|Scenario|Given|When|Then|SELECT|INSERT|UPDATE|WHERE|AND|OR|FROM|JOIN|true|false|null)\b|\b(\d+(?:\.\d+)?)\b|\b([A-Z][A-Za-z0-9_]*)\b/g;

  function highlightCode(codeEl) {
    if (!codeEl) return;
    const cls = codeEl.className || '';
    if (cls.includes('language-text')) return;
    const raw = codeEl.textContent;
    if (!raw || raw.length > 4000) return;

    const frag = document.createDocumentFragment();
    let last = 0;
    for (const match of raw.matchAll(TOKEN_RE)) {
      const idx = match.index;
      if (idx > last) frag.append(document.createTextNode(raw.slice(last, idx)));
      const span = document.createElement('span');
      if (match[1]) span.className = 'tok-cm';
      else if (match[2]) span.className = 'tok-str';
      else if (match[3]) span.className = 'tok-kw';
      else if (match[4]) span.className = 'tok-num';
      else if (match[5]) span.className = 'tok-type';
      span.textContent = match[0];
      frag.append(span);
      last = idx + match[0].length;
    }
    if (last < raw.length) frag.append(document.createTextNode(raw.slice(last)));
    codeEl.replaceChildren(frag);
  }

  document.querySelectorAll('.prose pre').forEach((pre) => {
    const codeEl = pre.querySelector('code');
    const rawText = codeEl ? codeEl.textContent : pre.textContent;
    highlightCode(codeEl);

    const shell = document.createElement('div');
    shell.className = 'code-shell';
    pre.before(shell);
    shell.append(pre);

    const btn = document.createElement('button');
    btn.className = 'copy';
    btn.type = 'button';
    btn.textContent = 'Copier';
    btn.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(rawText);
        btn.textContent = '✓ Copié';
      } catch {
        btn.textContent = 'Sélection manuelle';
      }
      setTimeout(() => {
        btn.textContent = 'Copier';
      }, 1600);
    });
    shell.append(btn);
  });

  // Recherche locale Ctrl+K avec surlignage DOM sûr (<mark>)
  const dialog = document.querySelector('#search-dialog');
  const queryInput = document.querySelector('#search-query');
  const resultsEl = document.querySelector('#search-results');
  const index = window.ATLAS_INDEX || [];

  const normalize = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();

  function appendHighlighted(parent, text, terms) {
    if (!terms.length) {
      parent.textContent = text;
      return;
    }
    const lower = normalize(text);
    let pos = 0;
    while (pos < text.length) {
      let bestIdx = -1;
      let bestLen = 0;
      for (const term of terms) {
        const found = lower.indexOf(term, pos);
        if (found !== -1 && (bestIdx === -1 || found < bestIdx)) {
          bestIdx = found;
          bestLen = term.length;
        }
      }
      if (bestIdx === -1) {
        parent.append(document.createTextNode(text.slice(pos)));
        break;
      }
      if (bestIdx > pos) {
        parent.append(document.createTextNode(text.slice(pos, bestIdx)));
      }
      const mark = document.createElement('mark');
      mark.textContent = text.slice(bestIdx, bestIdx + bestLen);
      parent.append(mark);
      pos = bestIdx + bestLen;
    }
  }

  function renderSearch() {
    if (!dialog || !queryInput || !resultsEl) return;
    const raw = queryInput.value.trim();
    const terms = normalize(raw).split(/\s+/).filter(Boolean);
    resultsEl.replaceChildren();

    let matches;
    if (!terms.length) {
      const hint = document.createElement('div');
      hint.className = 'search-hint';
      hint.textContent = 'Accès rapide — Fiches essentielles';
      resultsEl.append(hint);
      matches = index.filter((x) => x.url.startsWith('guide-')).slice(0, 8).map((x) => ({ x }));
    } else {
      matches = index
        .map((x) => {
          const title = normalize(x.title);
          const desc = normalize(x.desc);
          const cat = normalize(x.category);
          const body = normalize(x.text || '');
          const hay = `${title} ${cat} ${desc} ${body}`;
          const score = terms.reduce(
            (sum, t) =>
              sum +
              (title.includes(t) ? 10 : 0) +
              (cat.includes(t) ? 6 : 0) +
              (desc.includes(t) ? 4 : 0) +
              (body.includes(t) ? 1 : 0),
            0
          );
          return { x, score, match: terms.every((t) => hay.includes(t)) };
        })
        .filter((item) => item.match)
        .sort((a, b) => b.score - a.score)
        .slice(0, 18);
    }

    if (!matches.length) {
      const p = document.createElement('p');
      p.className = 'search-empty';
      p.textContent = 'Aucun résultat. Essaie un terme plus général (ex: API, SQL, SOLID, SLO).';
      resultsEl.append(p);
      return;
    }

    for (const { x } of matches) {
      const a = document.createElement('a');
      a.className = 'search-result';
      a.href = x.url;
      const strong = document.createElement('strong');
      appendHighlighted(strong, x.title, terms);
      const small = document.createElement('small');
      let detail = `${x.category} · ${x.desc}`;
      if (terms.length && !terms.some((t) => normalize(`${x.title} ${x.desc}`).includes(t)) && x.text) {
        const cleanBody = x.text.replace(/[#`*>\[\]|]/g, ' ').replace(/\s+/g, ' ').trim();
        const normBody = normalize(cleanBody);
        const hit = terms.map((t) => normBody.indexOf(t)).find((i) => i !== -1);
        if (hit !== undefined && hit !== -1) {
          const start = Math.max(0, hit - 36);
          const excerpt = (start > 0 ? '…' : '') + cleanBody.slice(start, start + 115) + '…';
          detail = `${x.category} · ${excerpt}`;
        }
      }
      appendHighlighted(small, detail, terms);
      a.append(strong, small);
      resultsEl.append(a);
    }
  }

  let lastFocusedBeforeSearch = null;

  function openSearch() {
    if (!dialog || !queryInput) return;
    if (!dialog.open) {
      lastFocusedBeforeSearch = document.activeElement instanceof HTMLElement ? document.activeElement : null;
      dialog.showModal();
    }
    queryInput.focus();
    renderSearch();
  }

  document.querySelectorAll('[data-search]').forEach((btn) => btn.addEventListener('click', openSearch));
  const closeBtn = document.querySelector('#close-search');
  if (closeBtn && dialog) closeBtn.addEventListener('click', () => dialog.close());
  if (queryInput) {
    queryInput.addEventListener('input', renderSearch);
    queryInput.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        resultsEl?.querySelector('a')?.focus();
      }
    });
  }
  if (resultsEl) {
    resultsEl.addEventListener('keydown', (e) => {
      if (!['ArrowDown', 'ArrowUp'].includes(e.key)) return;
      const links = [...resultsEl.querySelectorAll('a')];
      const i = links.indexOf(document.activeElement);
      e.preventDefault();
      if (e.key === 'ArrowUp' && i <= 0) queryInput?.focus();
      else links[Math.max(0, Math.min(links.length - 1, i + (e.key === 'ArrowDown' ? 1 : -1)))]?.focus();
    });
  }
  if (dialog) {
    dialog.addEventListener('click', (e) => {
      if (e.target === dialog) dialog.close();
    });
    dialog.addEventListener('close', () => {
      if (lastFocusedBeforeSearch && lastFocusedBeforeSearch.isConnected) {
        lastFocusedBeforeSearch.focus();
      }
      lastFocusedBeforeSearch = null;
    });
  }
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && dialog?.open) {
      e.preventDefault();
      dialog.close();
      return;
    }
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      openSearch();
    }
  });
})();
