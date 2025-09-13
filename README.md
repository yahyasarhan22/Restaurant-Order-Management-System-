
# Daily Sales Summary (Single File: `orders`, Multi-Item; Price Lines Ignored)

**Language:** Python (standard library only)  
**Main file:** `main.py`  
**Input file:** `orders` (single text file, no extension)  
**Output style:** Plain `print()` lines exactly as shown below (no custom functions)

---

## 1) Input Format (`orders`)

Each order is wrapped by `BEGIN_ORDER` / `END_ORDER`. You can include **price** lines in the file, but the program **ignores** them.

**Allowed items:** `Hummous, Fool, Falafel, Tea, Cola, Water`  
**Mode:** `In` (in-restaurant) or `Out` (takeaway)

**Example order block (with prices present but ignored by the code):**
```
BEGIN_ORDER
ID: 0001
MODE: In
ITEM: Hummous; QTY: 2
UNITPRICE: 8
LINETOTAL: 16
ITEM: Tea; QTY: 1
UNITPRICE: 2
LINETOTAL: 2
ORDER_TOTAL: 18
END_ORDER
```

Notes:
- Lines that start with `#` are comments and ignored.
- `UNITPRICE`, `LINETOTAL`, and `ORDER_TOTAL` lines may appear and will be skipped by the parser.


---

## 2) How It Works (Loops + Counters; No Functions)

- Read `orders` line-by-line.
- Between `BEGIN_ORDER` and `END_ORDER`:
  - Read `MODE:` first to know whether the order is **In** or **Out**.
  - For each `ITEM: Name; QTY: n` line, add `n` to the corresponding item counter in the correct bucket (In/Out).
  - At `END_ORDER`, increment the **order count** for that mode.
- **Price lines are explicitly skipped.** Add this near the top of your `if inside_order:` block:
```
# skip price/total lines (present in file but ignored by logic)
if line.upper().startswith(("UNITPRICE:", "LINETOTAL:", "ORDER_TOTAL:")):
    continue
```
- Unknown item names are ignored; malformed `ITEM` lines are skipped safely.
- Missing file is handled with `try/except FileNotFoundError`.

**Core counters (variables):**
```
Eat_In, Eat_Out = 0, 0
Hummous_In, Hummous_Out = 0, 0
Fool_In, Fool_Out = 0, 0
Falafel_In, Falafel_Out = 0, 0
Tea_In, Tea_Out = 0, 0
Cola_In, Cola_Out = 0, 0
Water_In, Water_Out = 0, 0
Total_Orders = 0
```

---

## 3) Running

1. Save your script as **main.py** (the simple loops/counters version).  
2. Place your input file next to it as **orders**.  
3. Run:
```
python3 main.py
```

Dependencies: None (Python ≥ 3.8).

---

## 4) Expected Output Format

This is the **exact** style  With the provided sample (18 orders), it prints:

```
========================= Daily Sales Summary =============================
Total orders: 18
========================= In-Restauran =============================
Orders In-Restaurant: 10
  Hummous(dishes): 6
  Fool(dishes): 7
  Falafel(portions): 7
  Tea(cups): 5
  Cola(cans): 5
  Water(bottles): 8
========================= Orders Takeaway =============================
Orders Takeaway: 8
  Hummous(dishes): 5
  Fool(dishes): 2
  Falafel(portions): 7
  Tea(cups): 8
  Cola(cans): 7
  Water(bottles): 5
================================
```

> Price lines in the input do not affect the totals; they are ignored by design.

---

## 5) Files

- `main.py` —  script (loops + counters; explicit skip for price lines).  
- `orders` — Example input file (single file with multiple orders and price lines; safe to ignore).  
- `README.md` — This document.

---

## 6) Assumptions & Notes
- Malformed `ITEM` lines are skipped safely.
- No monetary calculations are required for this project.
- Output formatting uses only `print()`.
