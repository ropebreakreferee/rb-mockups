// Compile the vendored rb-design theme to dist/rb-bootstrap.css and stage its fonts.
import * as sass from "sass";
import { cpSync, mkdirSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const entry = resolve(root, "vendor/rb-design/scss/rb-bootstrap.scss");
const outDir = resolve(root, "dist");
const fontSrc = resolve(root, "node_modules/@fontsource/big-shoulders-display/files");

mkdirSync(resolve(outDir, "fonts"), { recursive: true });

// The theme imports "../node_modules/bootstrap/..."; resolving that against this
// load path lands on <root>/node_modules/bootstrap.
const result = sass.compile(entry, {
  style: "compressed",
  quietDeps: true,
  silenceDeprecations: ["import", "global-builtin", "color-functions", "if-function"],
  loadPaths: [resolve(root, "node_modules")],
});
writeFileSync(resolve(outDir, "rb-bootstrap.min.css"), result.css);

for (const weight of [700, 800]) {
  cpSync(
    resolve(fontSrc, `big-shoulders-display-latin-${weight}-normal.woff2`),
    resolve(outDir, "fonts", `big-shoulders-display-${weight}.woff2`),
  );
}
console.log(`dist/rb-bootstrap.min.css  ${(Buffer.byteLength(result.css) / 1024).toFixed(1)} kB`);
