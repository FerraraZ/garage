import car from '../data/car.js';
import parts from '../data/parts.js';
import procedures from '../data/procedures.js';
import jobs from '../data/jobs.js';
import checks from '../data/checks.js';
import safety from '../data/safety.js';
import outer from '../data/outer.js';
import circuits, { colors } from '../data/circuits.js';
import { areas, files } from '../data/areas.js';
import { createViewer } from './viewer.js';

const $ = id => document.getElementById(id);
const el = (tag, props, ...kids) => { const { on, ...rest } = props || {}; const e = Object.assign(document.createElement(tag), rest); if (on) e.addEventListener('click', on); e.append(...kids.filter(k => k != null && k !== false)); return e; };
const store = { get(k) { try { return JSON.parse(localStorage.getItem('garage-' + k)); } catch { return null; } }, set(k, v) { try { v == null ? localStorage.removeItem('garage-' + k) : localStorage.setItem('garage-' + k, JSON.stringify(v)); } catch {} } };
const chevron = back => { const s = document.createElement('span'); s.innerHTML = `<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path d="M${back ? '15 4l-8 8 8 8' : '9 4l8 8-8 8'}" fill="none" stroke="currentColor" stroke-width="3"/></svg>`; return s.firstChild; };
let view, screen = () => {}, live = {}, area = 'bay';

// ---- areas of the car, and their model files
const areaOf = id => parts[id].area || files[parts[id].file]?.area || 'bay';
// where a step takes place: its own `area`, else where its part is, unless the job shows that part in its own area
const areaFor = (job, s) => s.area || s.part && !(job.shows || []).includes(s.part) && areaOf(s.part) || job.area || 'bay';
const here = new Set(); // files that are in
let turn = 0;
// run `then` once these files are in: at once if they are, otherwise when they have loaded and the user is still on this screen
function when(keys, name, then) {
  const mine = ++turn; $('load').hidden = true; if (!view) return; const miss = keys.filter(k => !here.has(k)); if (!miss.length) return then();
  const note = $('load'), sizes = {}, say = () => { if (mine === turn) note.textContent = `Loading ${name.toLowerCase()}, ${(Object.values(sizes).reduce((a, b) => a + b, 0) / 1048576).toFixed(1)} MB`; };
  note.hidden = false; say();
  Promise.all(miss.map(k => view.add(k, n => { sizes[k] = n; say(); }).then(() => here.add(k)))).then(() => { if (mine !== turn) return; note.hidden = true; then(); })
    .catch(e => { console.error(e); if (mine === turn) note.replaceChildren(`The ${name.toLowerCase()} didn’t load. `, el('button', { textContent: 'Try again', on: () => when(keys, name, then) })); });
}
// the model files a job works with; what is in others goes faint when it is in the way
const using = (job, a) => [...(a === 'bay' || (job.area || 'bay') === 'bay' ? ['base'] : []), ...procs(job.files)];
// load the rest of the car, one file after another, while the user looks around. Parts that aren't on the car wait until a job needs them
let busy = false;
async function rest() {
  if (busy) return; busy = true;
  for (const k of Object.keys(files)) if (!here.has(k) && Object.keys(parts).some(id => parts[id].file === k && !absent(id))) {
    const note = $('load'), say = n => { if (live.mode === 'home') { note.hidden = false; note.textContent = `Loading ${files[k].name}, ${(n / 1048576).toFixed(1)} MB`; } };
    try { await view.add(k, say); here.add(k); } catch (e) { console.error(e); } if (live.mode === 'home') note.hidden = true;
  }
  busy = false;
}

// ---- jobs: base procedures plus the extras the user ticked
const extras = id => (store.get('also-' + id) || []);
// a job, or one cause of a job that starts with checks: 'mirrors' or 'mirrors/wornActuator'
const root = id => id.split('/')[0];
function jobOf(id) { const [j, end] = id.split('/'), job = jobs[j]; if (!end) return job; const e = checks[j].ends[end]; return { ...job, also: null, related: null, procedures: [], parts: [], ...e, end: e }; }
// on a job that is done on one side at a time, each side has its own progress
const sideOf = id => jobOf(id).side ? sideFor(undefined, jobOf(id).side) : (jobOf(id).sides ? store.get('side-' + root(id)) || 'driver' : undefined);
// a check, an end or a step can name its own side; 'both' shows both
const sideFor = (own, side) => side === 'both' ? undefined : side || own;
// some parts and procedures depend on a job that has been done: `spare`, `until` and `ifDone` name it
// 'undertray/aluminum' is one version of a job: done if that is the one that was fitted
const isDone = id => { const [j, end] = id.split('/'); return !!(store.get('done-' + j) || store.get('done-' + j + '@passenger')) && (!end || store.get('version-' + j) === end); };
// a job with `ends` and no checks before them is a choice: which version of the part the user has
const choice = j => checks[j] && !checks[j].start;
const procs = list => (list || []).flatMap(p => typeof p === 'string' ? p : isDone(p.ifDone) ? p.proc || p.file : []);
const absent = (id, j) => { const p = parts[id]; return p.spare === true || !!p.spare && (root(p.spare) === j || !isDone(p.spare)) || !!p.until && p.until !== j && isDone(p.until); };
const onSide = (ids, side) => (ids || []).filter(p => !side || !parts[p].side || parts[p].side === side).flatMap(p => parts[p].nodes).map(n => side === 'passenger' && view?.hasNode(n + '_r') ? n + '_r' : n);
const key = id => id + (sideOf(id) === 'passenger' ? '@passenger' : '');
const allProcs = id => [...procs(jobs[id].procedures), ...(checks[id] ? [...Object.values(checks[id].steps || {}).map(s => s.run), ...Object.values(checks[id].ends).flatMap(e => procs(e.procedures))] : [])].filter(Boolean);
function plan(id) {
  const job = jobOf(id), on = extras(id), [j, end] = id.split('/'), st = end && progress(j), did = st && st.at === end ? done(j, st) : []; let list = procs(job.procedures), side = sideOf(id);
  if (did.length) list = list.length ? list.filter(p => !did.includes(p)) : [...did].reverse().map(p => checks[j].undo?.[p]).filter(Boolean); // the checks did part of the fix already
  for (const a of job.also || []) if (on.includes(a.id)) for (const [after, add] of a.insert || []) list.splice(list.indexOf(after) + 1, 0, ...add);
  const steps = list.flatMap((p, stage) => procedures[p].steps.map((s, i, all) => ({ ...s, side: sideFor(side, s.side), proc: p, stage, i, n: all.length })));
  return { job, list, steps, before: st && st.at === end ? history(j, st) : [] };
}
const stepsOf = list => list.flatMap(p => procedures[p].steps);
// ---- checks: where the user is ({ path: [[check, answer]], at }), and which work on the way is still undone
const progress = j => checks[j] && store.get('check-' + key(j));
const keep = (j, st) => store.set('check-' + key(j), st);
function done(j, st) {
  const c = checks[j]; let out = []; const work = p => { out = out.filter(q => c.undo?.[q] !== p); if (c.undo?.[p]) out.push(p); };
  for (const [k] of st.path) if (c.steps[k]?.run) work(c.steps[k].run); else for (const p of procs(c.ends[k]?.procedures)) work(p);
  return out;
}
// every step done so far, for what is on the car now
const history = (j, st) => st.path.flatMap(([k]) => { const c = checks[j].steps[k] || checks[j].ends[k], side = sideFor(sideOf(j), c?.side); return stepsOf(c?.run ? [c.run] : procs(c?.procedures)).map(s => ({ ...s, side: sideFor(side, s.side) })); });
const asked = (j, st) => st.path.filter(([k]) => checks[j].steps[k]?.ask).length;
// nodes that are off the car when step `at` begins
// parts that a step has folded, lowered or opened, and that are still like that when step `at` begins
function held(steps, at, before = []) { const h = {}; for (const { pose: p } of [...before, ...steps.slice(0, at)]) for (const q of [p || []].flat()) for (const id of q.parts) h[id] = q; return h; }
const flagged = Object.keys(parts).filter(id => parts[id].spare || parts[id].until);
function offCar(steps, at, before, j, show) {
  const off = new Set(flagged.filter(id => id !== show && absent(id, j)).flatMap(id => [...onSide([id]), ...onSide([id], 'passenger')]));
  const lay = (ids, side) => onSide(ids, side).forEach(n => off.delete(n)), s = steps[at];
  [...before, ...steps.slice(0, at)].forEach(t => { lay(t.fits, t.side); onSide(t.removes, t.side).forEach(n => off.add(n)); });
  if (show) lay([show]);
  if (s) lay([s.part, ...(s.with || []), ...(s.fits || [])].filter(p => p && (absent(p, j) || s.fits?.includes(p))), s.side);
  return off;
}
const place = id => { const saved = store.get('at-' + key(id)); if (!saved) return -1; const { steps } = plan(id); return steps.findIndex(s => s.proc === saved.proc && s.i === saved.i); };
const union = (list, key) => [...new Set(list.flatMap(p => procedures[p][key] || []))];

// ---- pieces of a sheet
const day = t => new Date(t).toLocaleDateString(undefined, { month: 'short', day: 'numeric' });
const check = () => el('span', { className: 'check', textContent: 'Check on car' });
const specTable = rows => el('dl', {}, ...rows.map(([k, v, c]) => { const dd = el('dd', { textContent: v }); if (c) dd.append(v ? ' ' : '', check()); return el('div', {}, el('dt', { textContent: k }), dd); }));
const row = (name, note, on, unsure) => el('li', {}, el('button', { className: 'row', on }, el('span', {}, name, unsure && ' ', unsure && check()), el('small', { textContent: note }), chevron()));
const block = (title, ...kids) => el('div', { className: 'block' }, el('h2', { textContent: title }), ...kids);
const bullets = list => el('ul', { className: 'bullets' }, ...list.map(t => el('li', { textContent: t })));

function frame({ mode, title, up, stage = '', count = '', tag = '' }) {
  open = null; unpeek(); delete document.body.dataset.part;
  document.body.dataset.mode = mode; $('title').textContent = title; $('stage').textContent = stage; $('count').textContent = count;
  $('up').hidden = !up; if (up) { $('upText').textContent = up[0]; $('up').onclick = up[1]; }
  $('rule').hidden = mode !== 'guide'; $('tag').textContent = tag; $('reset').hidden = true; $('sheet').scrollTop = 0; live = { mode };
}

// ---- home: the car, and the jobs
function home() {
  if (live.mode && live.mode !== 'home') view?.showAll(); // what was hidden for a job comes back after it
  screen = home; frame({ mode: 'home', title: car.name, stage: 'Tap any part for details' }); awake(false);
  $('sheet').replaceChildren(el('h2', { textContent: 'Jobs' }), el('ul', { className: 'rows' }, ...Object.keys(jobs).map(id => {
    const { steps } = plan(id), at = place(id), last = store.get('done-' + key(id)), st = progress(id);
    if (st) return row(jobs[id].name, checks[id].ends[st.at] ? checks[id].ends[st.at].name : `At check ${asked(id, st) + 1}`, () => openJob(id));
    if (choice(id)) { const on = Object.keys(checks[id].ends).map(e => id + '/' + e).find(e => place(e) >= 0); return row(jobs[id].name, on ? `At step ${place(on) + 1} of ${plan(on).steps.length}` : last ? 'Done ' + day(last) : `${Object.keys(checks[id].ends).length} versions`, () => openJob(on || id)); }
    return row(jobs[id].name, at >= 0 ? `At step ${at + 1} of ${steps.length}` : last ? 'Done ' + day(last) : checks[id] ? 'Starts with checks' : `${steps.length} steps`, () => openJob(id));
  })), el('h2', { id: 'wiring', textContent: 'Wiring' }), el('ul', { className: 'rows' }, ...Object.keys(circuits).map(id => row(circuits[id].name, circuits[id].system, () => openCircuit(id)))));
  $('load').hidden = true; turn++; if (view) { view.enter('car'); view.overview(areas.car.view); rest(); }
}

// ---- circuits: every stop from one end to the other, with the wires between them in their own colors
const owner = {}; for (const id in parts) if (!parts[id].hidden) for (const n of parts[id].nodes) owner[n] = id;
const partAt = n => n && (owner[n] || owner[n.replace(/_r$/, '')]);
const stopsOf = c => c.legs.flatMap(l => l.path.map(s => typeof s === 'string' ? { node: s } : s));
const shade = c => { const [a, b] = c.split('/').map(k => colors[k][1]); const s = el('i'); s.style.background = b ? `repeating-linear-gradient(${a} 0 9px, ${b} 9px 14px)` : a; return s; };
const inWords = list => { const t = list.map(c => c.split('/').map(k => colors[k][0]).join('/')).join(', '); return t[0].toUpperCase() + t.slice(1); };
function legOf({ name, branch, path }) {
  const list = []; let last = null;
  for (const s of path.slice(branch ? 1 : 0)) {
    const { node, name: own, note = '', check: unsure, colors: some } = typeof s === 'string' ? { node: s } : s, id = partAt(node), p = parts[id]; if (!p && !own || id && id === last) continue; last = id;
    const hues = some || p?.colors, tap = id && (() => { view?.sideOf(node); openPart(id); }), words = [own || p.name, unsure && ' ', unsure && check()], small = el('small', { textContent: hues ? inWords(hues) : note });
    const line = el('span', { className: 'line' + (hues ? ' wire' : '') }, ...(hues || []).map(shade)), text = el('span', {}, ...words, small);
    list.push(el('li', {}, tap ? el('button', { className: 'row', on: tap }, line, text, chevron()) : el('div', { className: 'row' }, line, text)));
  }
  return [name && el('h2', { textContent: name }), el('ol', { className: 'circuit' }, ...list)];
}
function openCircuit(id) {
  const c = circuits[id], nodes = [...new Set(stopsOf(c).map(s => s.node).filter(Boolean))], need = [...new Set(nodes.map(n => parts[partAt(n)]?.file).filter(Boolean))];
  if (live.mode === 'job' || live.mode === 'guide') view?.showAll();
  screen = () => openCircuit(id); frame({ mode: 'circuit', title: c.name, up: ['Wiring', () => { home(); $('wiring').scrollIntoView(); }], stage: c.system }); awake(false);
  $('sheet').replaceChildren(el('p', { id: 'does', textContent: c.does }), ...c.legs.flatMap(legOf).filter(Boolean));
  when(need, 'wiring', () => { view.enter('car'); view.circuit([...nodes, ...(c.with || [])], c.look); });
}

// ---- one part: its details take the place of the sheet, and closing them puts the sheet back
let open = null;
// every part joined to this one, and how. Each join is written down once in joins.js and shown on both parts.
const SIDES = { through: ['Runs through', 'Runs through here'], on: ['Mounted on', 'Mounted here'], holds: ['Holds', 'Held by'], around: ['Runs around', 'Belt'] };
const ROWS = ['Runs from and to', 'Runs from', 'Runs to', 'Runs through', 'Mounted on', 'Holds', 'Runs around', 'Mounted here', 'Line mounted here', 'Held by', 'Belt', 'Starts and ends here', 'Starts here', 'Ends here', 'Runs through here'];
function joined(id) {
  const p = parts[id], all = [], line = q => (q.specs || []).some(([k]) => /^Runs /.test(k)), runs = (q, k) => q.from === k ? q.to === k ? 'Runs from and to' : 'Runs from' : q.to === k && 'Runs to';
  for (const k in parts) {
    const q = parts[k]; if (q.hidden || k === id || (live.mode === 'home' || live.mode === 'circuit') && absent(k)) continue; // not on the car now let how = null;
    if (p.ends?.includes(k) || q.ends?.includes(id)) how = runs(p, k) || { 'Runs from and to': 'Starts and ends here', 'Runs from': 'Starts here', 'Runs to': 'Ends here' }[runs(q, id)] || (p.ends?.includes(k) ? 'Runs to' : 'Ends here');
    else for (const r in SIDES) how ||= p[r]?.includes(k) ? SIDES[r][0] : q[r]?.includes(id) && SIDES[r][1];
    if (how) all.push({ id: k, how, at: ROWS.indexOf(how === 'Mounted here' && line(q) ? 'Line mounted here' : how) + (p.on || p.around || []).indexOf(k) / 100, unsure: (p.specs || []).some(([name, , c]) => name === how && c) });
  }
  return all.sort((a, b) => a.at - b.at);
}
function partSpecs(id, near = joined(id)) {
  const p = parts[id];
  const cell = (k, v, c) => el('div', {}, el('dt', { textContent: k }), el('dd', {}, v, v && c ? ' ' : '', c && check()));
  // ends that are parts of the model are listed under Connected parts instead
  const cells = (p.specs || []).filter(([k]) => !/^Runs /.test(k) || !near.some(n => n.how === k || n.how === 'Runs from and to')).map(([k, v, c]) => cell(k, v, c));
  if (p.number) cells.unshift(cell('Part number', p.number));
  return cells.length > 0 && el('dl', {}, ...cells);
}
function openPart(id, point) {
  if (view && files[parts[id].file] && !here.has(parts[id].file)) return when([parts[id].file], areas[areaOf(id)].name, () => openPart(id, point)); // a connected part in another area
  const p = parts[id], sheet = $('sheet'), near = joined(id), used = [];
  if (!open) open = { kept: [...sheet.childNodes], scroll: sheet.scrollTop, tag: $('tag').textContent };
  if (live.mode === 'home') for (const j in jobs) {
    if ((jobs[j].parts.includes(id) || Object.values(checks[j]?.ends || {}).some(e => e.parts?.includes(id)))) used.push(row(jobs[j].name, 'Replace it', () => openJob(j)));
    else if (stepsOf(allProcs(j)).some(s => s.removes?.includes(id))) used.push(row(jobs[j].name, 'Comes off for this job', () => openJob(j)));
    else if ([...stepsOf(allProcs(j)), ...Object.values(checks[j]?.steps || {})].some(s => s.part === id)) used.push(row(jobs[j].name, 'Part of this job', () => openJob(j)));
  }
  const runs = live.mode === 'home' || live.mode === 'circuit' ? Object.keys(circuits).filter(c => stopsOf(circuits[c]).some(s => partAt(s.node) === id)) : [];
  const shut = el('button', { id: 'shut', on: closePart }, el('kbd', { textContent: 'Esc' })); shut.setAttribute('aria-label', 'Close details');
  shut.insertAdjacentHTML('beforeend', '<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19" fill="none" stroke="currentColor" stroke-width="3"/></svg>');
  unpeek(); document.body.dataset.part = id; $('tag').textContent = p.name;
  sheet.replaceChildren(...[el('div', { id: 'part' }, el('h2', { textContent: p.name }), shut), el('div', { id: 'peelPart' }, el('button', { id: 'hide', textContent: 'Hide', on: hidePart }), el('button', { id: 'isolate', textContent: 'Isolate', on: isolatePart })), p.does && el('p', { id: 'does', textContent: p.does }), partSpecs(id, near),
    near.length > 0 && block('Connected parts', el('ul', { className: 'rows' }, ...near.map(n => { const li = row(parts[n.id].name, n.how, () => openPart(n.id), n.unsure); li.firstChild.dataset.peek = n.id; return li; }))),
    runs.length > 0 && block('Wiring', el('ul', { className: 'rows' }, ...runs.map(c => row(circuits[c].name, circuits[c].system, () => openCircuit(c))))),
    used.length > 0 && block('Jobs', el('ul', { className: 'rows' }, ...used))].filter(Boolean));
  sheet.scrollTop = 0; view?.select(id, point); peel();
}
// ---- a connected part shows itself on the car while its row is under the pointer, has keyboard focus or is held with a finger
let peeked = null, peekIn = 0, press0 = null, mouse = null, rolled = false;
const rowAt = e => e.target.closest?.('[data-peek]')?.dataset.peek || null, focused = () => $('sheet').querySelector('[data-peek]:focus-visible')?.dataset.peek || null;
function peek(id, wait) { clearTimeout(peekIn); if (id !== peeked) peekIn = setTimeout(() => { peeked = id; $('tag').textContent = parts[id || document.body.dataset.part].name; view?.preview(id); }, wait); }
function unpeek() { clearTimeout(peekIn); peeked = null; rolled = false; }
{
  const sheet = $('sheet'), far = (a, e, d) => !a || Math.hypot(a.x - e.clientX, a.y - e.clientY) > d, here = e => ({ x: e.clientX, y: e.clientY });
  let clicked = null; // rows that slide under a resting pointer don't count, unless the list was rolled
  const hover = e => { if (e.pointerType === 'touch' || !open || !far(mouse, e, 0) && !rolled || !far(clicked, e, 6) && clicked) return; clicked = null; rolled = false; mouse = here(e); const id = rowAt(e); peek(id || focused(), id ? 50 : 110); };
  sheet.addEventListener('pointermove', hover); sheet.addEventListener('pointerover', hover); sheet.addEventListener('wheel', () => { rolled = true; }, { passive: true });
  sheet.addEventListener('pointerleave', e => { if (e.pointerType !== 'touch' && open) { mouse = null; peek(focused(), 110); } });
  sheet.addEventListener('focusin', e => { if (rowAt(e) && e.target.matches(':focus-visible')) peek(rowAt(e), 50); });
  sheet.addEventListener('focusout', e => { if (rowAt(e) && open) peek(null, 110); });
  // touch: held still for a moment, until release
  sheet.addEventListener('pointerdown', e => { clicked = null; press0 = null; if (e.pointerType !== 'touch') return; const id = rowAt(e); if (!id || !e.isPrimary) return; const p = press0 = { ...here(e), on: false }; p.wait = setTimeout(() => requestAnimationFrame(() => { if (press0 !== p) return; p.on = true; peek(id, 0); }), 350); }); // the frame lets a waiting move or release be heard first
  sheet.addEventListener('pointermove', e => { if (press0 && !press0.on && far(press0, e, 10)) { clearTimeout(press0.wait); press0 = null; } });
  for (const k of ['pointerup', 'pointercancel']) addEventListener(k, e => { if (!press0 || !e.isPrimary) return; clearTimeout(press0.wait); if (!press0.on) press0 = null; else if (open) peek(null, 0); });
  sheet.addEventListener('touchmove', e => { if (press0?.on && e.cancelable) e.preventDefault(); }, { passive: false });
  sheet.addEventListener('contextmenu', e => { if (press0) e.preventDefault(); });
  sheet.addEventListener('click', e => { if (press0?.on && e.detail) { press0 = null; e.stopPropagation(); e.preventDefault(); } else if (e.detail) clicked = here(e); }, true);
}
// ---- hide, isolate, see through
const press = (b, on) => b.setAttribute('aria-pressed', String(on));
function peel() {
  $('peel').hidden = !view?.peeled(); const id = document.body.dataset.part, hide = $('hide'); if (!open || !hide) return;
  hide.textContent = view.isHidden(id) ? 'Show' : 'Hide'; hide.disabled = view.needed(id); press($('isolate'), view.isolated() === id);
}
function hidePart() { const id = document.body.dataset.part; if ($('hide').disabled) return; if (view.isHidden(id)) return view.unhide(id); view.hide(id); closePart(); }
const isolatePart = () => view.isolate(document.body.dataset.part);
function closePart() {
  if (!open) return; const { kept, scroll, tag } = open; open = null; unpeek(); delete document.body.dataset.part;
  $('sheet').replaceChildren(...kept); $('sheet').scrollTop = scroll; $('tag').textContent = tag; view?.deselect();
}

// ---- tools, parts and safety
function openJob(id) {
  const { job, list, steps, before } = plan(id), [j, end] = id.split('/'), st = progress(j), found = st && st.at === end, tree = !end && checks[j], at = place(id), on = extras(id); area = areaFor(job, { part: job.part }); screen = () => openJob(id); awake(false);
  frame({ mode: 'job', title: job.name, up: end ? [jobs[j].name, () => openJob(j)] : ['Jobs', home], stage: tree ? tree.start ? 'Starts with checks' : `${Object.keys(tree.ends).length} versions` : found && !job.ok && end !== 'none' ? 'Cause found' : steps.length ? `${steps.length} ${steps.length === 1 ? 'step' : 'steps'}` : 'Checks finished', tag: parts[job.part].name });
  const need = [...job.parts, ...(job.also || []).filter(a => on.includes(a.id)).map(a => a.part)];
  const tick = a => el('li', {}, el('label', { className: 'tick' }, el('input', { type: 'checkbox', checked: on.includes(a.id), onchange: e => { store.set('also-' + id, e.target.checked ? [...on, a.id] : on.filter(x => x !== a.id)); const y = $('sheet').scrollTop; openJob(id); $('sheet').scrollTop = y; } }),
    el('span', {}, el('b', { textContent: 'Replace the ' + parts[a.part].name.toLowerCase() }), el('small', { textContent: a.why }))));
  const safe = [...new Set([...union(list, 'safety'), ...(tree?.safety || [])])], tools = [...new Set([...union(list, 'tools'), ...(tree?.tools || [])])], supplies = union(list, 'supplies');
  const sides = job.sides && !end && el('div', { id: 'areas', role: 'group', ariaLabel: 'Side of the car' }, ...['driver', 'passenger'].map(s => { const b = el('button', { textContent: s === 'driver' ? 'Driver’s side' : 'Passenger’s side', on: () => { store.set('side-' + j, s); openJob(id); } }); b.setAttribute('aria-pressed', String(s === sideOf(j))); return b; }));
  const go = (textContent, on) => el('button', { className: 'go', textContent, on }), again = () => { keep(j, null); store.set('at-' + key(id), null); runCheck(j); };
  const over = () => { for (const e in checks[j].ends) store.set('at-' + key(j + '/' + e), null); keep(j, null); runCheck(j); };
  const undoLast = () => { keep(j, { path: st.path.slice(0, -1), at: st.path.at(-1)[0], i: 9999 }); runCheck(j); };
  const nav = tree && !tree.start ? el('nav', { hidden: true }) : tree ? el('nav', { className: st ? 'two' : 'one' }, st && el('button', { textContent: 'Start over', on: over }), go(!st ? 'Start checks' : tree.ends[st.at] ? 'Continue' : `Continue at check ${asked(j, st) + 1}`, () => runCheck(j)))
    : !steps.length && end ? el('nav', { className: 'two' }, el('button', { textContent: 'Check again', on: again }), go('Finish', () => finish(id)))
    : found && at <= 0 ? el('nav', { className: 'two' }, el('button', { textContent: 'Back', on: undoLast }), go(end === 'none' || job.ok ? 'Put parts back' : 'Start', () => guide(id, 0)))
    : null;
  $('sheet').replaceChildren(...[sides, job.why && el('p', { id: 'does', textContent: job.why }), job.advice && block('What to do next', bullets(job.advice))].filter(Boolean),
    ...(tree ? [block(tree.start ? 'Causes' : tree.ask || 'Which one do you have?', el('ul', { className: 'rows' }, ...Object.entries(tree.ends).filter(([, e]) => e.procedures?.length).map(([k, e]) => row(e.name, (n => place(j + '/' + k) >= 0 ? `At step ${place(j + '/' + k) + 1} of ${n}` : isDone(j + '/' + k) ? 'Fitted' : `${n} ${n === 1 ? 'step' : 'steps'}`)(plan(j + '/' + k).steps.length), () => openJob(j + '/' + k)))))] : []),
    ...(safe.length ? [block('Safety', bullets(safe.map(k => safety[k])))] : []),
    ...(need.length + supplies.length && !tree ? [block('Parts', el('ul', { className: 'lines' }, ...need.map(p => el('li', {}, el('span', { textContent: parts[p].name }), el('b', { textContent: parts[p].number || '' }))), ...supplies.map(t => el('li', { textContent: t }))))] : []),
    ...(job.also?.length ? [block('While you’re in there', el('ul', { className: 'ticks' }, ...job.also.map(tick)))] : []),
    ...(tools.length ? [block('Tools', bullets(tools))] : []),
    ...(steps.length && !tree ? [block('Stages', el('ol', { className: 'rows' }, ...list.map((p, i) => row(procedures[p].name, `${procedures[p].steps.length} ${procedures[p].steps.length === 1 ? 'step' : 'steps'}`, () => guide(id, steps.findIndex(s => s.stage === i))))))] : []),
    ...(job.related?.length ? [block('Related jobs', el('ul', { className: 'rows' }, ...job.related.filter(([j]) => jobs[j]).map(([j, why]) => row(jobs[j].name, why, () => openJob(j)))))] : []),
    ...(!end && isDone(j) ? [el('p', { id: 'done' }, el('span', { textContent: 'Marked as done' }), el('button', { textContent: 'Not done', on: () => { for (const s of ['', '@passenger']) store.set('done-' + j + s, null); openJob(id); } }))] : []),
    nav || el('nav', { className: at > 0 ? 'two' : 'one' }, at > 0 && el('button', { textContent: 'Start over', on: () => guide(id, 0) }), el('button', { className: 'go', textContent: at > 0 ? `Continue at step ${at + 1}` : 'Start', on: () => guide(id, Math.max(0, at)) })));
  view?.enter(area, using(job, area), job.shows, sideOf(id)); when(procs(job.files), areas[area].name, () => view.feature(job.part, job.view, job.seeThrough, offCar([], 0, before, j, job.part), held([], 0, before)));
}

// ---- the guide
// finishing a fix: ask if it helped, go on with the checks, or end the job
function finish(id) {
  const [j, end] = id.split('/'), e = end && checks[j].ends[end], st = end && progress(j), on = st && st.at === end; store.set('at-' + key(id), null);
  if (end && choice(j)) for (const k in checks[j].ends) store.set('at-' + key(j + '/' + k), null);
  const go = to => { keep(j, { path: [...st.path, [end, null]], at: to }); runCheck(j); };
  if (on && e.then) return go(e.then);
  const stop = () => { if (end) keep(j, null); if (!end || e.ok || e.procedures?.length) { store.set('done-' + key(j), Date.now()); if (end && choice(j)) store.set('version-' + j, end); } home(); };
  if (!on || !e.after) return stop();
  const again = () => finish(id), job = jobOf(id); screen = again;
  frame({ mode: 'guide', title: job.name, up: ['Job', () => openJob(id)], stage: 'Last check' }); $('rule').hidden = true;
  $('sheet').replaceChildren(el('p', { id: 'do', textContent: e.after.ask }), answers([['Yes', stop], ['No', () => go(e.after.no)]])); live = { mode: 'guide' };
}
const answers = list => el('ul', { id: 'answers' }, ...list.map(([textContent, on]) => el('li', {}, el('button', { textContent, on }))));
// one check, or a step of the work on the way to the next one
function runCheck(j) {
  const c = checks[j], st = progress(j) || { path: [], at: c.start }, node = c.steps[st.at]; if (!node) return openJob(j + '/' + st.at);
  const job = jobs[j], before = history(j, st), num = asked(j, st) + 1, go = (a, to) => { keep(j, { path: [...st.path, [st.at, a]], at: to }); runCheck(j); };
  const back = () => { if (!st.path.length) return openJob(j); const [k] = st.path.at(-1), run = c.steps[k]?.run || c.ends[k]; keep(j, { path: st.path.slice(0, -1), at: k, i: run ? 9999 : 0 }); runCheck(j); };
  keep(j, st); screen = () => runCheck(j); awake(true);
  const own = sideFor(sideOf(j), node.side), steps = (node.run ? procedures[node.run].steps.map(s => ({ ...s, side: sideFor(own, s.side) })) : [{ ...node, side: own }]), i = Math.min(st.i || 0, steps.length - 1), s = steps[i]; area = areaFor(job, { ...s, area: s.area || node.area }); const to = k => { keep(j, { ...st, i: k }); runCheck(j); };
  frame({ mode: 'guide', title: job.name, up: ['Job', () => openJob(j)], stage: node.run ? procedures[node.run].name : 'Checks', count: node.run ? `Step ${i + 1} of ${steps.length}` : `Check ${num}`, tag: s.part ? parts[s.part].name : '' }); $('rule').hidden = true;
  const next = node.run && (() => i < steps.length - 1 ? to(i + 1) : go(null, node.to)), prev = () => node.run && i ? to(i - 1) : back();
  stepSheet(s, prev, node.run ? el('button', { className: 'go', id: 'next', textContent: 'Next', on: next }) : null, node.ask && [el('h2', { id: 'ask', textContent: node.ask }), answers(node.answers.map(([t, k], a) => [t, () => go(a, k)]))]);
  live = { mode: 'guide', next, back: prev }; view?.enter(area, using(job, area), job.shows, s.side); when(procs(job.files), areas[area].name, () => view.show(s, offCar(steps, i, before, j), job.view || areas[area].view, held(steps, i, before)));
}
function stepSheet(s, back, next, more) {
  const help = el('ul', { id: 'help', hidden: true }, ...(s.stuck || []).map(t => el('li', { textContent: t })));
  const stuck = s.stuck?.length > 0 && el('button', { id: 'stuck', textContent: 'Stuck?', on: () => { help.hidden = !help.hidden; stuck.setAttribute('aria-expanded', String(!help.hidden)); if (!help.hidden) help.scrollIntoView({ block: 'nearest' }); } }); if (stuck) { stuck.setAttribute('aria-expanded', 'false'); stuck.setAttribute('aria-controls', 'help'); }
  const prev = el('button', { on: back }, chevron(true)); prev.setAttribute('aria-label', next ? 'Previous step' : 'Back');
  $('sheet').replaceChildren(...[el('p', { id: 'do', textContent: s.do }), s.specs?.length > 0 && specTable(s.specs), help, ...(more || []), el('nav', { className: next ? '' : 'pair' }, prev, stuck, next)].filter(Boolean));
}
function guide(id, at) {
  const { job, list, steps, before } = plan(id), s = steps[at], total = steps.length; area = areaFor(job, s); screen = () => guide(id, at); awake(true);
  store.set('at-' + key(id), { proc: s.proc, i: s.i });
  frame({ mode: 'guide', title: job.name, up: ['Job', () => openJob(id)], stage: procedures[s.proc].name, count: `Step ${at + 1} of ${total}`, tag: s.part ? parts[s.part].name : '' });
  $('rule').replaceChildren(...list.map((p, i) => { const li = el('li', { className: i === s.stage ? 'now' : i < s.stage ? 'past' : '' }); if (i === s.stage) for (let k = 0; k < s.n; k++) li.append(el('i', { className: k <= s.i ? 'on' : '' })); return li; }));
  const next = () => { if (at < total - 1) return guide(id, at + 1); finish(id); }, back = () => at ? guide(id, at - 1) : openJob(id);
  stepSheet(s, back, el('button', { className: 'go', id: 'next', textContent: at === total - 1 ? 'Finish' : 'Next', on: next }));
  live = { mode: 'guide', next, back }; view?.enter(area, using(job, area), job.shows, s.side); when(procs(job.files), areas[area].name, () => view.show(s, offCar(steps, at, before, root(id)), areas[area].view, held(steps, at, before)));
}

$('undo').onclick = () => view.undo(); $('showAll').onclick = () => view.showAll();
$('see').onclick = () => { const on = $('see').getAttribute('aria-pressed') !== 'true'; press($('see'), on); view.seeThrough(on); };
$('reset').onclick = () => { view.recentre(); $('reset').hidden = true; };
addEventListener('keydown', e => { if (e.key === 'Escape') closePart(); if (open) { if (e.ctrlKey || e.metaKey || e.altKey || e.repeat) return; const k = e.key.toLowerCase(); if (k === 'h') hidePart(); if (k === 'i') isolatePart(); return; } if (e.key === 'ArrowRight') live.next?.(); if (e.key === 'ArrowLeft') live.back?.(); });

// keep the screen on while a guide is open
let lock = null, wantLock = false;
async function awake(on) { wantLock = on; try { if (on && !lock) { lock = await navigator.wakeLock.request('screen'); lock.addEventListener('release', () => { lock = null; }); } else if (!on && lock) await lock.release(); } catch {} }
document.addEventListener('visibilitychange', () => { if (!document.hidden && wantLock) awake(true); });

// callout: label parked near a corner, leader line to the part
function callout(p) {
  const w = $('view').clientWidth, h = $('view').clientHeight, tag = $('tag'), none = !p || !tag.textContent; tag.style.visibility = none ? 'hidden' : ''; if (none) { $('leader').style.visibility = 'hidden'; return; }
  const px = p.x * w, py = p.y * h, tw = tag.offsetWidth, left = px > w / 2 ? 16 : w - tw - 16, head = $('peel').hidden ? 18 : 68, top = py < head + 72 ? h - tag.offsetHeight - 68 : head;
  $('leader').style.visibility = p.seen && px > 0 && px < w && py > 0 && py < h ? '' : 'hidden'; tag.style.transform = `translate(${left}px,${top}px)`;
  const ex = left + (px > w / 2 ? tw - 14 : 14), ey = py < head + 72 ? top : top + tag.offsetHeight;
  for (const id of ['l1', 'l2']) { const l = $(id); l.setAttribute('x1', ex); l.setAttribute('y1', ey); l.setAttribute('x2', px); l.setAttribute('y2', py); }
  $('dot').setAttribute('cx', px); $('dot').setAttribute('cy', py);
}

home();
try {
  store.set('version', null); // left over from when there were two sets of parts
  const paths = await (await fetch('model/paths.json')).json();
  view = await createViewer($('gl'), { model: car.model, paths, parts, areas, files, outer, absent, onPeel: peel, onFrame: callout, onMoved: () => { $('reset').hidden = false; }, onPick: (id, point) => id ? openPart(id, point) : closePart(),
    onProgress: n => { $('load').textContent = `Loading engine bay, ${(n / 1048576).toFixed(1)} MB`; } });
  $('load').hidden = true; $('see').hidden = false; $('view').classList.add('ready'); (screen || home)(); window.garage = { ...view, guide, openJob, openCircuit, openPart, closePart, home, plan, check: runCheck, finish, ready: () => $('load').hidden };
} catch (e) { console.error(e); $('load').textContent = 'The 3D view didn’t load. Reload the page to try again.'; }
