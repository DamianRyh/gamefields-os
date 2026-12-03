/* Galeria Lab (gamefields.eu, motyw 1.0.42): prace z Gamefields Lab — zdjęcia, filmy, polubienia, remiks, zgłoszenia.
   API: inc/lab-gallery.php (gflab/v1). Publikacja odbywa się w kreatorze (lab/lab-share.js). */
(function () {
  'use strict';
  var C = window.GFLabGallery || {}, API = C.api || '/wp-json/gflab/v1/', RECEIPTS = 'gf-lab-receipts';
  var root = document.querySelector('[data-gflab-gallery]');
  if (!root) return;
  var grid = root.querySelector('[data-gflab-grid]'), more = root.querySelector('[data-gflab-more]'), modeSel = root.querySelector('[data-gflab-mode]');
  var q = {mode: root.getAttribute('data-mode') || '', sort: root.getAttribute('data-sort') === 'top' ? 'top' : 'new', page: 1, pages: 1}, items = {}, dlg = null;

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]; }); }
  function receipts() { try { var v = JSON.parse(localStorage.getItem(RECEIPTS) || '[]'); return Array.isArray(v) ? v : []; } catch (e) { return []; } }
  function api(path, opt) {
    return fetch(API + path, Object.assign({credentials: 'omit', headers: {'Accept': 'application/json'}}, opt || {})).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (d) { if (!r.ok) throw new Error(d.message || 'Galeria jest chwilowo niedostępna.'); return d; });
    });
  }
  function date(s) { try { return new Date(s).toLocaleDateString('pl-PL', {day: 'numeric', month: 'long', year: 'numeric'}); } catch (e) { return ''; } }
  function card(it) {
    items[it.id] = it;
    var img = it.images[0];
    return '<article class="gflab-card"><button type="button" class="gflab-open" data-open="' + esc(it.id) + '" aria-label="' + esc(it.title) + ' — otwórz">' +
      (img ? '<img src="' + esc(img.card) + '" alt="" loading="lazy" decoding="async">' : '') +
      (it.video ? '<span class="gflab-badge">▶ film</span>' : '') + (it.images.length > 1 ? '<span class="gflab-count">' + it.images.length + ' zdj.</span>' : '') +
      '</button><div class="gflab-meta"><h3>' + esc(it.title) + '</h3><p>' + esc([it.nickname, it.modeLabel].filter(Boolean).join(' · ')) + '</p>' +
      '<button type="button" class="gflab-like" data-like="' + esc(it.id) + '" aria-pressed="' + (it.liked ? 'true' : 'false') + '" aria-label="Podoba mi się">♥ <b>' + (it.likes || 0) + '</b></button></div></article>';
  }
  function load(reset) {
    if (reset) { q.page = 1; grid.innerHTML = '<p class="gflab-empty">Ładuję galerię…</p>'; }
    var params = 'works?page=' + q.page + '&sort=' + q.sort + (q.mode ? '&mode=' + encodeURIComponent(q.mode) : '');
    return api(params).then(function (d) {
      q.pages = d.pages || 1;
      var html = (d.items || []).map(card).join('');
      if (reset) grid.innerHTML = html || '<p class="gflab-empty">Jeszcze nikt nie opublikował tu swojej przestrzeni. Bądź pierwszy — w kreatorze kliknij „📸 Zdjęcia i film”.</p>';
      else grid.insertAdjacentHTML('beforeend', html);
      more.hidden = q.page >= q.pages;
    }).catch(function (e) { if (reset) grid.innerHTML = '<p class="gflab-empty">' + esc(e.message) + ' <button type="button" data-retry>Spróbuj ponownie</button></p>'; });
  }

  function like(id, btns) {
    var it = items[id], on = !(it && it.liked);
    return api('works/' + id + '/like', {method: on ? 'POST' : 'DELETE'}).then(function (d) {
      if (it) { it.liked = d.liked; it.likes = d.likes; }
      document.querySelectorAll('[data-like="' + id + '"]').forEach(function (b) { b.setAttribute('aria-pressed', d.liked ? 'true' : 'false'); var n = b.querySelector('b'); if (n) n.textContent = d.likes; });
    }).catch(function (e) { alert(e.message); });
  }
  function b64(state) { var bytes = new TextEncoder().encode(JSON.stringify(state)), raw = ''; for (var i = 0; i < bytes.length; i++) raw += String.fromCharCode(bytes[i]); return btoa(raw).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
  function remix(id) {
    return api('works/' + id + '/remix', {method: 'POST'}).then(function (d) {
      var url = d.lab + (d.lab.indexOf('?') < 0 ? '?' : '&') + 'v=wp1#projekt=' + b64(d.state || {});
      var frame = document.querySelector('iframe[src*="/lab/index.html"]');
      if (frame) { if (dlg) dlg.close(); frame.src = url; frame.scrollIntoView({behavior: 'smooth', block: 'start'}); }
      else window.open(url, '_blank', 'noopener');
    }).catch(function (e) { alert(e.message); });
  }
  function shareLink(it) {
    var data = {title: it.title + ' · Galeria Gamefields Lab', text: 'Zobacz przestrzeń zaprojektowaną w Gamefields Lab', url: it.url};
    if (navigator.share) return navigator.share(data).catch(function () {});
    return navigator.clipboard.writeText(it.url).then(function () { status('Skopiowano link do pracy.'); }, function () { prompt('Skopiuj link:', it.url); });
  }
  function status(t) { var s = dlg && dlg.querySelector('.gflab-d-status'); if (s) s.textContent = t; }
  function open(id) {
    var it = items[id];
    var p = it && it.images ? Promise.resolve(it) : api('works/' + id).then(function (d) { items[id] = d; return d; });
    p.then(function (it) {
      if (!dlg) {
        dlg = document.createElement('dialog'); dlg.className = 'gflab-dialog'; document.body.appendChild(dlg);
        dlg.addEventListener('click', function (e) {
          var t = e.target;
          if (t === dlg || t.closest('[data-close]')) { dlg.close(); return; }
          var cur = dlg.getAttribute('data-id'), x = items[cur];
          if (t.closest('[data-thumb]')) { show(Number(t.closest('[data-thumb]').getAttribute('data-thumb'))); return; }
          if (t.closest('[data-like]')) { like(cur); return; }
          if (t.closest('[data-remix]')) { remix(cur); return; }
          if (t.closest('[data-share]') && x) { shareLink(x); return; }
          if (t.closest('[data-report]')) { report(cur); return; }
          if (t.closest('[data-withdraw]')) { withdraw(cur); }
        });
        dlg.addEventListener('close', function () { var v = dlg.querySelector('video'); if (v) v.pause(); var u = new URL(location.href); if (u.searchParams.has('praca')) { u.searchParams.delete('praca'); history.replaceState(null, '', u.pathname + u.search + u.hash); } });
      }
      var media = it.images.map(function (im, i) { return {kind: 'image', src: im.full, w: im.w, h: im.h, thumb: im.card, i: i}; });
      if (it.video) media.push({kind: 'video', src: it.video, thumb: it.images[0] && it.images[0].card});
      dlg.setAttribute('data-id', it.id); dlg._media = media;
      var mine = receipts().some(function (r) { return r.id === it.id; });
      dlg.innerHTML = '<div class="gflab-d"><button type="button" class="gflab-x" data-close aria-label="Zamknij">✕</button>' +
        '<div class="gflab-d-media"><div class="gflab-d-main"></div>' + (media.length > 1 ? '<div class="gflab-d-thumbs">' + media.map(function (m, i) { return '<button type="button" data-thumb="' + i + '" aria-label="' + (m.kind === 'video' ? 'Film' : 'Zdjęcie ' + (i + 1)) + '">' + (m.thumb ? '<img src="' + esc(m.thumb) + '" alt="">' : '') + (m.kind === 'video' ? '<span>▶</span>' : '') + '</button>'; }).join('') + '</div>' : '') + '</div>' +
        '<div class="gflab-d-info"><p class="gflab-k">' + esc(it.modeLabel) + '</p><h2>' + esc(it.title) + '</h2><p class="gflab-d-by">' + (it.nickname ? 'Autor: <b>' + esc(it.nickname) + '</b> · ' : '') + esc(date(it.createdAt)) + '</p>' +
        (it.pattern || it.palette ? '<p class="gflab-d-spec">' + esc([it.pattern && 'Wzór: ' + it.pattern, it.palette && 'Paleta: ' + it.palette].filter(Boolean).join(' · ')) + '</p>' : '') +
        (it.colors && it.colors.length ? '<p class="gflab-swatches">' + it.colors.map(function (c) { return '<i style="background:' + esc(c) + '" title="' + esc(c) + '"></i>'; }).join('') + '</p>' : '') +
        '<div class="gflab-d-actions"><button type="button" class="gflab-btn gflab-primary" data-remix>Stwórz podobną w Lab</button><button type="button" class="gflab-btn gflab-like" data-like="' + esc(it.id) + '" aria-pressed="' + (it.liked ? 'true' : 'false') + '">♥ <b>' + (it.likes || 0) + '</b></button><button type="button" class="gflab-btn" data-share>Udostępnij</button></div>' +
        '<p class="gflab-d-note">„Stwórz podobną” otwiera ten projekt w kreatorze jako Twoją kopię' + (it.remixes ? ' (już ' + it.remixes + ' ' + (it.remixes === 1 ? 'osoba skorzystała' : 'osób skorzystało') + ')' : '') + '. Oryginał autora się nie zmieni.</p>' +
        '<p class="gflab-d-small">' + (mine ? '<button type="button" class="gflab-link" data-withdraw>Wycofaj moją publikację</button> · ' : '') + '<button type="button" class="gflab-link" data-report>Zgłoś</button></p><p class="gflab-d-status" role="status" aria-live="polite"></p></div></div>';
      show(0);
      if (!dlg.open) dlg.showModal();
      var u = new URL(location.href); u.searchParams.set('praca', it.id); history.replaceState(null, '', u.pathname + u.search + '#galeria-lab');
    }).catch(function (e) { alert(e.message); });
  }
  function show(i) {
    var m = dlg._media[i], box = dlg.querySelector('.gflab-d-main'); if (!m) return;
    box.innerHTML = m.kind === 'video' ? '<video src="' + esc(m.src) + '" controls playsinline autoplay muted loop></video>' : '<img src="' + esc(m.src) + '" alt="Zdjęcie przestrzeni ' + (i + 1) + '">';
    dlg.querySelectorAll('[data-thumb]').forEach(function (b) { b.setAttribute('aria-current', String(Number(b.getAttribute('data-thumb')) === i)); });
  }
  function report(id) {
    var reason = prompt('Dlaczego zgłaszasz tę pracę? (np. nieodpowiednia treść, naruszenie praw)');
    if (reason === null) return;
    api('works/' + id + '/report', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({reason: reason.slice(0, 200)})}).then(function () { status('Dziękujemy. Zgłoszenie trafiło do moderacji Gamefields.'); }, function (e) { status(e.message); });
  }
  function withdraw(id) {
    var r = receipts().filter(function (x) { return x.id === id; })[0];
    if (!r || !confirm('Wycofać tę publikację? Zdjęcia i film zostaną usunięte.')) return;
    api('works/' + id, {method: 'DELETE', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({key: r.key})}).then(function () {
      try { localStorage.setItem(RECEIPTS, JSON.stringify(receipts().filter(function (x) { return x.id !== id; }))); } catch (e) { /* ignore */ }
      dlg.close(); load(true);
    }, function (e) { status(e.message); });
  }

  root.addEventListener('click', function (e) {
    var t = e.target;
    if (t.closest('[data-open]')) open(t.closest('[data-open]').getAttribute('data-open'));
    else if (t.closest('[data-like]')) like(t.closest('[data-like]').getAttribute('data-like'));
    else if (t.closest('[data-sort]')) { q.sort = t.closest('[data-sort]').getAttribute('data-sort'); root.querySelectorAll('[data-sort]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-sort') === q.sort)); }); load(true); }
    else if (t.closest('[data-retry]')) load(true);
  });
  more.addEventListener('click', function () { q.page++; load(false); });
  if (modeSel) modeSel.addEventListener('change', function () { q.mode = modeSel.value; load(true); });
  window.addEventListener('message', function (e) {
    if (e.origin !== location.origin || !e.data || e.data.type !== 'gf-lab-published') return;
    q.sort = 'new'; load(true);
  });
  load(true).then(function () {
    var id = new URLSearchParams(location.search).get('praca');
    if (id && /^[a-f0-9]{16}$/.test(id)) { root.scrollIntoView({block: 'start'}); open(id); }
  });
})();
