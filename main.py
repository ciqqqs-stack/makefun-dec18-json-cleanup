import os
# Entry text is the Node.js 22 program judged by the bounty (<=1000 chars).
ENTRY = """// JSON Cleanup (Node 22, stdlib only): first record per id wins,
// every field preserved, sort by numeric id ascending (negatives ok).
const chunks = [];
process.stdin.on('data', c => chunks.push(c));
process.stdin.on('end', () => {
  const records = JSON.parse(Buffer.concat(chunks).toString('utf8') || '[]');
  const seen = new Set();
  const kept = [];
  for (const r of records) {
    if (!seen.has(r.id)) { seen.add(r.id); kept.push(r); }
  }
  kept.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(kept));
});
"""
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
