// Live editor: runs only when a signed-in editor opens the site.
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const bar = $('#editbar'), msg = $('#editmsg'), saveBtn = $('#save');
  const csrf = $('meta[name=csrf]').content;
  const pending = new Map();

  const say = (text, state = '') => { msg.textContent = text; bar.dataset.state = state; };
  const post = (url, body) => fetch(url, {
    method: 'POST', headers: { 'Content-Type': 'application/json', 'X-CSRFToken': csrf }, body: JSON.stringify(body),
  }).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });

  const read = el => {
    const t = el.innerText.replace(/\u00a0/g, ' ');
    return el.hasAttribute('data-multi') ? t.replace(/\n{3,}/g, '\n\n').trim() : t.replace(/\s*\n\s*/g, ' ').trim();
  };

  $$('[data-f]').forEach(el => {
    const multi = el.hasAttribute('data-multi');
    el.contentEditable = 'true';
    el.spellcheck = true;
    el.addEventListener('keydown', e => { if (e.key === 'Enter' && !multi) { e.preventDefault(); el.blur(); } });
    el.addEventListener('paste', e => {
      e.preventDefault();
      const t = (e.clipboardData || window.clipboardData).getData('text/plain');
      document.execCommand('insertText', false, multi ? t : t.replace(/\s*\n\s*/g, ' '));
    });
    el.addEventListener('input', () => {
      pending.set(`${el.dataset.m}|${el.dataset.id}|${el.dataset.f}`, el);
      say('Unsaved changes', 'dirty');
    });
  });

  async function saveAll() {
    if (!pending.size) return true;
    const changes = [...pending.values()].map(el => ({ model: el.dataset.m, id: el.dataset.id, field: el.dataset.f, value: read(el) }));
    say('Saving…');
    try {
      await post(bar.dataset.save, { changes });
      pending.clear();
      say('Saved. Your portfolio is updated.', 'ok');
      return true;
    } catch {
      say('Could not save. Check your connection and try again.', 'err');
      return false;
    }
  }

  saveBtn.addEventListener('click', saveAll);
  addEventListener('keydown', e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 's') { e.preventDefault(); saveAll(); }
  });
  addEventListener('beforeunload', e => { if (pending.size) { e.preventDefault(); e.returnValue = ''; } });

  document.addEventListener('click', async e => {
    const add = e.target.closest('[data-add]'), del = e.target.closest('[data-del]');
    if (!add && !del) return;
    e.preventDefault();
    if (del && !confirm('Delete this item? This cannot be undone.')) return;
    if (!(await saveAll())) return;
    try {
      if (add) await post(bar.dataset.addUrl, { model: add.dataset.add, category: add.dataset.category });
      else await post(bar.dataset.delUrl, { model: del.dataset.del, id: del.dataset.id });
      pending.clear();
      location.reload();
    } catch { say('That did not work. Try again.', 'err'); }
  });
})();
