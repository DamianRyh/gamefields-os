import { createHash } from 'node:crypto';
import { readFile } from 'node:fs/promises';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const [studio, configPath] = process.argv.slice(2);
const config = JSON.parse(await readFile(configPath, 'utf8'));
const sources = new Map();
for (const [path, expected] of Object.entries(config.sources)) {
  const bytes = await readFile(join(studio, path));
  const digest = createHash('sha256').update(bytes).digest('hex');
  if (digest !== expected) throw new Error(`SHA-256 mismatch: ${path}`);
  sources.set(path, bytes);
}

const surfaceModel = config.surfaceModel;
const catalog = JSON.parse(sources.get('public/sport-surfaces/catalog.json'));
const surface = catalog.items.find(item => item.id === surfaceModel);
const equipment = JSON.parse(sources.get('lib/sport-equipment-manifest.json'));
const { loadSportEquipment } = await import(
  pathToFileURL(join(studio, 'components/sport-equipment-meshes.ts'))
);

// Resolve Studio's fetch calls from the pinned local bytes.
globalThis.fetch = async url => new Response(sources.get('public' + url), {
  status: sources.has('public' + url) ? 200 : 404,
});
const parts = [
  ...JSON.parse(sources.get(`public/sport-surfaces/${surfaceModel}.json`)),
  ...await loadSportEquipment({ surfaceModel }, new AbortController().signal),
];
console.log(JSON.stringify({ config, surface, conceptOnly: equipment.conceptOnly, parts }));
