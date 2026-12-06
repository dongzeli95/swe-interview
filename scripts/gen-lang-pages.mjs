// Regenerate algorithm/<topic>/md/<name>.md from the cpp/ and python/ sources so each
// page carries every available language. The in-page toggle (scripts/lang.html) picks which to show.
// Usage: node scripts/gen-lang-pages.mjs <book-root>   (run on the temporary build copy)
import fs from "node:fs";
import path from "node:path";

const root = path.resolve(process.argv[2] ?? ".");
const algo = path.join(root, "algorithm");
const LANGS = [
  { id: "cpp", dir: "cpp", ext: ".cpp", fence: "cpp" },
  { id: "python", dir: "python", ext: ".py", fence: "python" },
];

let count = 0;
for (const topic of fs.readdirSync(algo, { withFileTypes: true })) {
  if (!topic.isDirectory()) continue;
  const tdir = path.join(algo, topic.name);
  const names = new Set();
  for (const l of LANGS) {
    const d = path.join(tdir, l.dir);
    if (!fs.existsSync(d)) continue;
    for (const f of fs.readdirSync(d)) if (f.endsWith(l.ext)) names.add(f.slice(0, -l.ext.length));
  }
  for (const name of names) {
    // Hand-written study notes (prose beyond code fences) are kept as-is.
    const mdFile = path.join(tdir, "md", name + ".md");
    if (fs.existsSync(mdFile)) {
      const prose = fs.readFileSync(mdFile, "utf8").replace(/```[\s\S]*?```/g, "").replace(/\s+/g, "");
      if (prose.length > 200) continue;
    }
    const blocks = [];
    for (const l of LANGS) {
      const f = path.join(tdir, l.dir, name + l.ext);
      if (!fs.existsSync(f)) continue;
      const code = fs.readFileSync(f, "utf8").replace(/\n+$/, "");
      // {% raw %} keeps HonKit's template engine from choking on `{{`, `{%`, `{#` in code.
      blocks.push(`{% raw %}
\`\`\`${l.fence}
${code}
\`\`\`
{% endraw %}
`);
    }
    fs.mkdirSync(path.join(tdir, "md"), { recursive: true });
    fs.writeFileSync(path.join(tdir, "md", name + ".md"), blocks.join("\n"));
    count++;
  }
}
console.log(`gen-lang-pages: wrote ${count} pages`);
