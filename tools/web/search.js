// The search field: it finds projects, algorithms and libraries while somebody types.
// The names come from search.json, and they get into the page as text, never as HTML.
(() => {
  'use strict';
  const form = document.querySelector('form.find');
  if (!form) return;
  const field = form.querySelector('input'), box = form.querySelector('.found'), said = box.querySelector('p'), list = box.querySelector('ul');
  const index = new URL(form.dataset.index, document.baseURI), base = new URL('.', index);
  const plain = text => text.toLowerCase().normalize('NFKD').replace(/[^a-z0-9]+/g, '');
  const words = text => text.toLowerCase().normalize('NFKD').split(/[^a-z0-9]+/).filter(Boolean);
  // Words of a question that say nothing about what somebody looks for.
  const empty = new Set(('a all algorithm algorithms an and any are cbom code cryptographic cryptography crypto do does encryption example examples find for has have in is it library libraries list lists of ' +
    'open or project projects show software source support supports that the their there use used uses using what where which who with').split(' '));
  let entries = null, loading = null;

  function load() {
    loading ??= fetch(index).then(answer => {
      if (!answer.ok) throw new Error('no index');
      return answer.json();
    }).then(all => {
      const topics = (rows, folder, sort) => rows.map(([name, at, n, about, also]) =>
        ({name, folder, at, n, rank: sort, note: `${about ? about + ', ' : ''}${n} ${n === 1 ? 'project' : 'projects'}`, also: words(also + ' ' + about), key: plain(name), parts: words(name)}));
      entries = [
        ...all.projects.map(([name, at, about]) => ({name, folder: 'projects', at, n: 0, rank: 0, note: about, also: words(about), key: plain(name), parts: words(name)})),
        ...topics(all.algorithms, 'algorithms', 1), ...topics(all.libraries, 'libraries', 2),
        {name: 'Post-quantum algorithms', folder: 'post-quantum', at: '', n: 999, rank: 0, note: 'who names one in the source', also: ['pqc', 'pq', 'quantum', 'postquantum', 'safe', 'resistant'], key: 'postquantumalgorithms', parts: ['post', 'quantum', 'algorithms']}
      ];
    }).catch(() => { loading = null; });
    return loading;
  }

  // How well one word fits an entry: 0 is not at all.
  function fit(entry, word) {
    if (entry.key === word) return 100;
    if (entry.parts.includes(word)) return 60;
    if (entry.key.startsWith(word)) return 50;
    if (entry.also.includes(word)) return 40;
    if (entry.parts.some(part => part.startsWith(word))) return 30;
    if (word.length > 2 && entry.key.includes(word)) return 20;
    if (word.length > 2 && entry.also.some(part => part.startsWith(word))) return 10;
    return 0;
  }

  function search(text) {
    const those = words(text).filter(word => !empty.has(word)), whole = those.join('');
    if (!those.length) return [];
    const scored = entries.map(entry => {
      const each = those.map(word => fit(entry, word)), hits = each.filter(Boolean).length;
      // The 1 of "TLS 1.3" alone is no reason to show SHA-1.
      if (hits < those.length && !those.some((word, n) => each[n] && !/^\d{1,2}$/.test(word))) return {entry, hits: 0, score: 0};
      // "ml kem 768" and "sha256" are names too, when they are read as one word.
      const all = entry.key === whole ? 200 : whole.length > 1 && entry.key.startsWith(whole) ? 120 : whole.length > 2 && entry.key.includes(whole) ? 70 : 0;
      return {entry, hits: all ? those.length : hits, score: all + each.reduce((sum, one) => sum + one, 0) / those.length};
    }).filter(one => one.hits);
    const most = Math.max(0, ...scored.map(one => one.hits));
    // What fits every word stands alone. When nothing does, each word finds its own.
    return scored.filter(one => one.hits === most || one.score >= 60 / those.length)
      .sort((a, b) => b.hits - a.hits || b.score - a.score || a.entry.rank - b.entry.rank || b.entry.n - a.entry.n || a.entry.name.length - b.entry.name.length)
      .map(one => one.entry);
  }

  // How many letters are wrong, missing or too many when somebody begins to type this name.
  function mistakes(word, name) {
    let row = [...name, ''].map((_, n) => n);
    [...word].forEach((letter, i) => {
      const next = [i + 1];
      for (let n = 1; n <= name.length; n++) next.push(Math.min(row[n] + 1, next[n - 1] + 1, row[n - 1] + (letter === name[n - 1] ? 0 : 1)));
      row = next;
    });
    return Math.min(...row);
  }

  // The names for a word with a typing mistake: one letter in a word of four or more, two from eight on.
  function similar(text) {
    const those = words(text).filter(word => !empty.has(word));
    const far = entry => Math.max(...those.map(word => {
      const least = Math.min(...[entry.key, ...entry.parts].map(name => mistakes(word, name)));
      return least <= (word.length < 4 ? 0 : word.length < 8 ? 1 : 2) ? least : 9;
    }));
    return those.length ? entries.map(entry => ({entry, off: far(entry)})).filter(one => one.off < 9)
      .sort((a, b) => a.off - b.off || a.entry.rank - b.entry.rank || b.entry.n - a.entry.n || a.entry.name.length - b.entry.name.length).map(one => one.entry) : [];
  }

  function close() { box.hidden = true; }

  function show() {
    const text = field.value.trim();
    if (!text) { close(); return; }
    if (!entries) {
      load().then(() => { if (entries) show(); else { said.textContent = 'The names could not be loaded. Load the page again, or use the tables.'; list.replaceChildren(); box.hidden = false; } });
      return;
    }
    const exact = search(text), found = exact.length ? exact : similar(text), first = found.slice(0, 12);
    said.textContent = found.length && !exact.length ? `No name here is written like that. ${first.length === 1 ? 'This one is' : 'These are'} close to it.` : found.length > first.length ? `${found.length} names fit. These ${first.length} fit best.` : found.length ? `${found.length} ${found.length === 1 ? 'name fits' : 'names fit'}.`
      : words(text).every(word => empty.has(word)) ? 'Type the name of a project, an algorithm or a library.' : 'No name here fits. It can still be in a project: the lists hold what the tool found.';
    list.replaceChildren(...first.map(entry => {
      const row = document.createElement('li'), way = document.createElement('a'), name = document.createElement('b'), note = document.createElement('span');
      way.href = new URL(entry.folder + '/' + (entry.at ? encodeURIComponent(entry.at) + '/' : ''), base).href;
      name.textContent = entry.name;
      note.textContent = entry.note;
      way.append(name, note);
      row.append(way);
      return row;
    }));
    box.hidden = false;
  }

  field.addEventListener('focus', () => { load(); if (field.value.trim()) show(); });
  field.addEventListener('input', show);
  form.addEventListener('submit', event => {
    event.preventDefault();
    // Whoever types fast is there before the names are.
    load().then(() => {
      show();
      const first = list.querySelector('a');
      if (!box.hidden && first) location.assign(first.href);
    });
  });
  form.addEventListener('keydown', event => {
    const ways = [...list.querySelectorAll('a')], at = ways.indexOf(document.activeElement);
    // The field opens the list when it gets the focus, so the list closes after that.
    if (event.key === 'Escape') { field.focus(); close(); }
    else if (event.key === 'ArrowDown' && !box.hidden && ways.length) { event.preventDefault(); ways[Math.min(at + 1, ways.length - 1)].focus(); }
    else if (event.key === 'ArrowUp' && at >= 0) { event.preventDefault(); (ways[at - 1] ?? field).focus(); }
  });
  document.addEventListener('click', event => { if (!form.contains(event.target)) close(); });
  form.addEventListener('focusout', event => { if (event.relatedTarget && !form.contains(event.relatedTarget)) close(); });
})();
