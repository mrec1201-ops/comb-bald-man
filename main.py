# make.fun one-liner entry: writes the entry text to /output/entry.txt.
# No network; deterministic.
# Gate: 1-199 chars; this text is 113 chars.
import os
TEXT = "Sir, this comb isn't for hair — it's for the confidence of owning a comb while having absolutely nothing to lose."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
p = os.path.join(out, "entry.txt")
with open(p, "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
os.chmod(p, 0o644)
