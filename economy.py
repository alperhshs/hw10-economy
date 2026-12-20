# --- FILE READING AND COLUMN INDEXING ---
# Reads acnh_items.csv using UTF-8 encoding, removes the header row,
# and stores the index of each column name in variables.
items = []
with open("acnh_items.csv", "r", encoding="utf-8") as f:
    for line in f:
        items.append(line.strip().split(","))

header = items.pop(0)
N = header.index("name")
C = header.index("category")
S = header.index("sell")
B = header.index("buy")


# --- HELPER SORTING FUNCTION ---
# Sorts dictionary items from highest to lowest and prints the top n results.
def top(counts, n):
    pairs = []
    for key in counts:
        pairs.append((counts[key], key))
    pairs.sort(reverse=True)
    for i in range(n):
        count, key = pairs[i]
        print(f"{i + 1}. {key:<20} {count:>8,}")


# --- QUESTION 1: TOP 5 LARGEST CATEGORIES ---
# Loops through all items to count how many belong to each category,
# then uses top() to print the 5 categories with the most items.
categories = {}
for item in items:
    cat = item[C]
    if cat in categories:
        categories[cat] += 1
    else:
        categories[cat] = 1

print("=== 1. TOP 5 CATEGORIES ===")
top(categories, 5)
print()


# --- QUESTION 2: 5 MOST EXPENSIVE BUYABLE ITEMS ---
# Filters out items where buy is 'NA', converts buy prices to integers,
# sorts them in descending order, and prints the top 5 with thousand commas.
expensive = []
for item in items:
    if item[B] != "NA":
        expensive.append((int(item[B]), item[N]))

expensive.sort(reverse=True)
print("=== 2. MOST EXPENSIVE ITEMS ===")
for i in range(5):
    price, name = expensive[i]
    print(f"{i + 1}. {name:<20} {price:>10,}")
print()


# --- QUESTION 3: AVERAGE SELL PRICE PER CATEGORY ---
# Calculates total sell value and item count per category (skipping 'NA'),
# then sorts averages to find the highest and lowest valued categories.
cat_total = {}
cat_count = {}
for item in items:
    if item[S] != "NA":
        cat = item[C]
        sell = int(item[S])
        if cat in cat_total:
            cat_total[cat] += sell
            cat_count[cat] += 1
        else:
            cat_total[cat] = sell
            cat_count[cat] = 1

cat_avg = []
for cat in cat_total:
    avg = cat_total[cat] / cat_count[cat]
    cat_avg.append((avg, cat))

cat_avg.sort(reverse=True)
best_avg, best_cat = cat_avg[0]
worst_avg, worst_cat = cat_avg[-1]

print("=== 3. AVERAGE SELL PER CATEGORY ===")
for avg, cat in cat_avg:
    print(f"{cat:<20} {avg:>8.1f}")
print(f"Worth the most : {best_cat} ({best_avg:,.1f})")
print(f"Worth the least: {worst_cat} ({worst_avg:,.1f})")
print()

# --- QUESTION 4: THE ECONOMY RULE (BUY VS. SELL COMPARISON) ---
# Compares items that have both sell and buy prices.
# Shows that the sell price is 1/4 (25%) of the buy price and explains why.
both_count = 0
four_x_count = 0
for item in items:
    if item[S] != "NA" and item[B] != "NA":
        both_count += 1
        sell = int(item[S])
        buy = int(item[B])
        if buy // 4 == sell:
            four_x_count += 1

print("=== 4. THE ECONOMY RULE ===")
print(f"Items with both sell and buy: {both_count:,}")
print(f"Items where sell is 25% of buy: {four_x_count:,}")
print("Rule: Sell price is 1/4 (25%) of buy price (buy = sell * 4).")
print("Why: Prevents players from buying and reselling items for infinite money.")
print()

# --- QUESTION 5 (CUSTOM QUESTION): 5 CHEAPEST BUYABLE ITEMS ---
# Filters items where buy is not 'NA', sorts them from lowest to highest,
# and prints the 5 cheapest items that can be bought from the shop.
cheapest = []
for item in items:
    if item[B] != "NA":
        cheapest.append((int(item[B]), item[N]))

cheapest.sort()
print("=== 5. CHEAPEST BUYABLE ITEMS ===")
print("Question: What are the 5 cheapest items that can be bought?")
for i in range(5):
    price, name = cheapest[i]
    print(f"{i + 1}. {name:<20} {price:>10,}")
print()

# --- QUESTION 6: SUMMARY ECONOMY REPORT ---
# Prints a single clean summary table using the variables calculated above.
top_cat_pairs = []
for cat in categories:
    top_cat_pairs.append((categories[cat], cat))
top_cat_pairs.sort(reverse=True)
biggest_cat_count, biggest_cat = top_cat_pairs[0]
top_price, top_item = expensive[0]
low_price, low_item = cheapest[0]

print("=" * 40)
print(f"{'ACNH ECONOMY REPORT':^40}")
print("=" * 40)
print(f"{'Total items':<23}{len(items):>17,}")
print(f"{'Total categories':<23}{len(categories):>17,}")
print("-" * 40)
print(f"{'Biggest category':<23}{biggest_cat:>17}")
print(f"{'Biggest cat. items':<23}{biggest_cat_count:>17,}")
print(f"{'Most expensive item':<23}{top_item:>17}")
print(f"{'Highest buy price':<23}{top_price:>17,}")
print(f"{'Cheapest buyable item':<23}{low_item:>17}")
print(f"{'Lowest buy price':<23}{low_price:>17,}")
print("-" * 40)
print(f"{'Highest avg sell':<23}{best_cat:>17}")
print(f"{'Lowest avg sell':<23}{worst_cat:>17}")
print(f"{'Sell / Buy ratio':<23}{'25% (1/4)':>17}")
print("=" * 40)