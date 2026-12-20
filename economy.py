items = []
with open("acnh_items.csv", "r", encoding="utf-8") as f:
    for line in f:
        items.append(line.strip().split(","))


header = items.pop(0)
N = header.index("name")
C = header.index("category")
S = header.index("sell")
B = header.index("buy")

def top(counts, n):
    pairs = []
    for key in counts:
        pairs.append((counts[key], key))
    pairs.sort(reverse=True)
    for i in range(n):
        count, key = pairs[i]
        print(f"{i + 1}. {key:<20} {count:>10,}")