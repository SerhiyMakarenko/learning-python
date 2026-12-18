from collections import Counter

words = ["ok", "err", "ok", "ok", "warn"]

counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
