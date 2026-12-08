// Construit les decks Slidev du cours en HTML statique.
//   node build.mjs <dossier de sortie> [cm01 cm02 ...]
// Chaque deck cmXX.md est construit dans <sortie>/cmXX/, avec un chemin de
// base relatif (routerMode: hash) : il fonctionne quel que soit l'endroit où
// le site est publié. Les figures du cours (../figures/*.png, produites par
// make) sont copiées dans public/figures avant la construction.
import { execFileSync } from "node:child_process";
import { cpSync, mkdirSync, readdirSync, rmSync } from "node:fs";
import { join, resolve } from "node:path";

const out = resolve(process.argv[2] ?? "dist");
const decks = process.argv.length > 3
  ? process.argv.slice(3)
  : readdirSync(".").filter((f) => /^cm\d\d\.md$/.test(f)).map((f) => f.slice(0, -3));

rmSync("public/figures", { recursive: true, force: true });
mkdirSync("public/figures", { recursive: true });
for (const f of readdirSync("../figures").filter((f) => f.endsWith(".png"))) {
  cpSync(join("../figures", f), join("public/figures", f));
}

for (const d of decks) {
  console.log(`--- ${d}`);
  execFileSync("npx", ["slidev", "build", `${d}.md`, "--base", "./", "--out", join(out, d)],
               { stdio: "inherit" });
}
