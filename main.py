#Yahya Sarhan
#Anwar Radwan

# ---------- counters ----------
Eat_In, Eat_Out = 0, 0
Hummous_In, Hummous_Out = 0, 0
Fool_In, Fool_Out = 0, 0
Falafel_In, Falafel_Out = 0, 0
Tea_In, Tea_Out = 0, 0
Cola_In, Cola_Out = 0, 0
Water_In, Water_Out = 0, 0
Total_Orders = 0

# ---------- config ----------
FILE = "orders.txt" #input file name

# ----------  parser ----------
inside_order = False # Flag
current_mode = None  # In or Out

with open(FILE, "r", encoding="utf-8") as f: #open file in reading mode
    for raw in f: # Read the file line by line
        line = raw.strip() # Remove white spaces and new line (\n)
        # Note: line start with '#' it's just for explain the input file
        if not line or line.startswith("#"): # Skip empty line and line start with #
            continue

        if line == "BEGIN_ORDER":
            Total_Orders += 1
            inside_order = True
            current_mode = None
            continue

        if line == "END_ORDER":
            if current_mode == "In":
                Eat_In += 1
            elif current_mode == "Out":
                Eat_Out += 1
            inside_order = False
            current_mode = None
            continue

        if inside_order:
            if line.upper().startswith(("UNITPRICE:", "LINETOTAL:", "ORDER_TOTAL:")): # Skip the price
                continue
            if line.startswith("MODE:"):
                # format: Mode: Name

                # Take right side after (":", 1)
                # .strip() to remove white spaces and '\n'
                # .title() => "laptop" → "Laptop"
                current_mode = line.split(":", 1)[1].strip().title()

            elif line.startswith("ITEM:"):
                # format: ITEM: Name; QTY: int
                try:
                    #example line: line = "ITEM: laptop; QTY: 5"
                    left, right = line.split(";", 1) #split the line to two part (left = "ITEM: laptop", right = " QTY: 5")
                    item = left.split(":", 1)[1].strip().title() # "laptop" → "Laptop"
                    qty = int(right.split(":", 1)[1].strip()) # "5" → 5 (integer)
                except Exception:
                    # bad line, just skip
                    continue

                if current_mode == "In": # Increase counter in restaurant
                    if item == "Hummous":
                        Hummous_In += qty
                    elif item == "Fool":
                        Fool_In += qty
                    elif item == "Falafel":
                        Falafel_In += qty
                    elif item == "Tea":
                        Tea_In += qty
                    elif item == "Cola":
                        Cola_In += qty
                    elif item == "Water":
                        Water_In += qty

                elif current_mode == "Out": #Increase counter out restaurant
                    if item == "Hummous":
                        Hummous_Out += qty
                    elif item == "Fool":
                        Fool_Out += qty
                    elif item == "Falafel":
                        Falafel_Out += qty
                    elif item == "Tea":
                        Tea_Out += qty
                    elif item == "Cola":
                        Cola_Out += qty
                    elif item == "Water":
                        Water_Out += qty

# ---------- print summary ----------

print("========================= Daily Sales Summary =============================")
"================================"
print("Total orders:", Total_Orders)
print("========================= In-Restaurant =============================")
#              print Orders In-Restaurant
print("Orders In-Restaurant:", Eat_In)
print("  Hummous(dishes):", Hummous_In)
print("  Fool(dishes):", Fool_In)
print("  Falafel(portions):", Falafel_In)
print("  Tea(cups):",   Tea_In)
print("  Cola(cans):",  Cola_In)
print("  Water(bottles):", Water_In)
print("========================= Orders Takeaway =============================")
#           print Orders Takeaway
print("Orders Takeaway:", Eat_Out)
print("  Hummous(dishes):", Hummous_Out)
print("  Fool(dishes):",    Fool_Out)
print("  Falafel(portions):", Falafel_Out)
print("  Tea(cups):",     Tea_Out)
print("  Cola(cans):",    Cola_Out)
print("  Water(bottles):",   Water_Out)
print("================================")