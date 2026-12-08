// Construit en HTML statique tous les decks Slidev du site.
//   node slides.mjs <dossier de sortie> [filtre ...]
// Decks reconnus :
//   - <cours>/slides/<deck>/slides.md  -> <sortie>/<cours>/slides/<deck>/
//   - <cours>/slides/cmNN.md            -> <sortie>/<cours>/slides/cmNN/
//     (decks partageant le dossier <cours>/slides : composants, style, public)
// Les filtres retiennent les decks dont le chemin contient l'une des chaînes
// données (ex. « signaux_aleatoires », « cm04 »).
// Chaque deck est construit avec un chemin de base relatif (routerMode: hash) :
// il fonctionne quel que soit l'endroit où le site est publié.
// Pour biomedical_optics, les figures du cours (biomedical_optics/figures/*.png,
// produites par make) sont copiées dans biomedical_optics/slides/public/figures.
import { execFileSync } from "node:child_process";
import { cpSync, existsSync, mkdirSync, readdirSync, rmSync } from "node:fs";
import { join, resolve } from "node:path";

const root = resolve(import.meta.dirname);
const out = resolve(process.argv[2] ?? "_build/html");
const filters = process.argv.slice(3);
const skip = new Set(["node_modules", "public", "_build", "locales", "_static", ".git"]);

const decks = [];
for (const course of readdirSync(root, { withFileTypes: true })) {
  if (!course.isDirectory() || skip.has(course.name) || course.name.startsWith(".")) continue;
  const dir = join(course.name, "slides");
  if (!existsSync(join(root, dir))) continue;
  for (const e of readdirSync(join(root, dir), { withFileTypes: true })) {
    if (e.isFile() && /^cm\d\d\.md$/.test(e.name)) {
      decks.push({ entry: join(dir, e.name), name: join(dir, e.name.slice(0, -3)) });
    } else if (e.isDirectory() && existsSync(join(root, dir, e.name, "slides.md"))) {
      decks.push({ entry: join(dir, e.name, "slides.md"), name: join(dir, e.name) });
    }
  }
}
const selected = decks
  .filter((d) => !filters.length || filters.some((f) => d.name.includes(f)))
  .sort((a, b) => a.name.localeCompare(b.name));

if (selected.some((d) => d.name.startsWith("biomedical_optics/"))) {
  const pub = join(root, "biomedical_optics/slides/public/figures");
  const fig = join(root, "biomedical_optics/figures");
  rmSync(pub, { recursive: true, force: true });
  mkdirSync(pub, { recursive: true });
  for (const f of readdirSync(fig).filter((f) => f.endsWith(".png"))) cpSync(join(fig, f), join(pub, f));
}

for (const d of selected) {
  console.log(`--- ${d.name}`);
  const dest = join(out, d.name);
  rmSync(dest, { recursive: true, force: true });
  execFileSync("npx", ["slidev", "build", d.entry, "--base", "./", "--out", dest],
               { cwd: root, stdio: "inherit" });
}
console.log(`${selected.length} deck(s) construit(s) dans ${out}`);
