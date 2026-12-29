import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {test} from 'node:test';
import {fileURLToPath} from 'node:url';

const cwd = fileURLToPath(new URL('../../../', import.meta.url));
const read = path => readFileSync(cwd + path, 'utf8');
const run = (...args) => execFileSync('python3', ['-B', '-m', ...args],
  {cwd, encoding: 'utf8', maxBuffer: 4 * 1024 * 1024});
const projection = JSON.parse(run('software.trials.source.catalogue'));
const rows = projection.instruments;
const register = read('prototype/shared/instruments.jsonl').trim().split('\n').map(JSON.parse);

test('only the first 130 studies, with independent variants and two physical layouts each', () => {
  assert.deepEqual(projection.counts, {studies: 130, independentInstruments: 390, physicalLayouts: 780});
  assert.deepEqual(projection.drift.excludedStudies, register.slice(130).map(r => r.id));
  const expected = register.slice(0, 130).flatMap(r => ['Core', 'A', 'B'].map(v => r.id + '-' + v));
  assert.deepEqual(rows.map(r => r.key), expected);
  assert.equal(new Set(rows.flatMap(r => r.fronts.map(f => f.id))).size, 780);
  for (const [i, row] of rows.entries()) {
    const study = register[Math.floor(i / 3)];
    const delta = row.variant === 'Core' ? {add: [], remove: []} : study[row.variant];
    const ids = study.Core.filter(x => !delta.remove.includes(x)).concat(delta.add);
    assert.deepEqual(row.order, ids);
    assert.deepEqual(row.circuitOrder.toSorted(), ids.toSorted());
    assert.equal(row.circuit.sha256, row.design.circuitSha256);
    assert.equal(row.revision, '064c6d5260f7850a5fb2b4190850dda1d98925ce');
    assert.equal(row.hold, true);
    assert.deepEqual(row.capabilities, {playback: false});
    assert.deepEqual(row.fronts.map(f => f.id), ['Compact', 'Play'].map(v => row.key + '-' + v));
    for (const front of row.fronts) {
      assert.deepEqual(front.order.toSorted(), ids.concat(row.supplements).sort());
      assert.equal(front.link, '/prototype-data/' + front.id + '-visual_evidence.svg');
    }
  }
  assert.doesNotMatch(JSON.stringify(rows), /"(population|mpn|parts|sources|supplier|evidence)":/);
});

test('all viewer links select their front after version and layout filtering', () => {
  const cards = rows.flatMap(row => row.fronts.map((front, i) =>
    ({...front, version: row.variant, layout: ['Compact', 'Play'][i], selected: row.design.selected})));
  for (const card of cards) {
    const url = new URL(card.viewer, 'https://example.invalid');
    assert.equal(url.pathname, '/docs/prototype/panels/');
    const version = url.searchParams.get('versions') ?? 'Core';
    const layout = url.searchParams.get('layouts') ?? 'Recommended';
    const matches = cards.filter(c => c.version === version &&
      c.layout === (layout === 'Recommended' ? c.selected : layout));
    const selected = matches.find(c => c.id === url.searchParams.get('front'));
    assert.equal(selected?.id, card.id, card.viewer);
    assert.equal(layout, card.layout);
    assert.equal(version, card.version);
  }
});

test('round-trip study, variant and front routes, including authored first picks', () => {
  const first = read('doc/src/content/docs/prototype/first-picks/index.mdx');
  const sets = JSON.parse(read('prototype/curation/sets.json'));
  for (const id of ['P001', 'P028', 'P037', 'P061', 'P065']) {
    const variants = rows.filter(r => r.study === id);
    assert.equal(variants.length, 3);
    assert.ok(first.includes('](' + variants[0].link + ')'));
    for (const row of variants) {
      const url = new URL(row.link, 'https://example.invalid');
      assert.equal(url.pathname.split('/')[3].toUpperCase() + '-' + url.searchParams.get('variant'), row.key);
      for (const f of row.fronts)
        assert.equal(new URL(f.viewer, url).searchParams.get('front'), f.id);
    }
  }
  for (const set of sets) {
    const keys = Object.keys(set.choices);
    assert.ok(first.includes('?set=' + keys.map(k => k + '-Compact').join(',') + ')'));
    for (const [index, key] of keys.entries()) {
      const row = rows.find(r => r.key === key);
      assert.ok(first.includes('](' + row.link + ')'));
      assert.ok(row.picks.some(p => p.set === set.id && p.index === index));
    }
  }
});

test('reject mutated copies of accepted sources', () => {
  run('software.trials.source.test_catalogue');
});
