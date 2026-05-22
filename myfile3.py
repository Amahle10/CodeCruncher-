# Path to txt file
txt_file_path = "./word3.txt"


def parse_value(value):
    """
    Converts strings like:
    5M -> 5000000
    800K -> 800000
    """
    value = value.strip().upper()

    if "M" in value:
        return float(value.replace("M", "")) * 1_000_000
    if "K" in value:
        return float(value.replace("K", "")) * 1_000
    return float(value)


def growth(start, current):
    change = current - start
    percent = (change / start) * 100 if start != 0 else 0
    return change, percent


# Read file
with open(txt_file_path, "r") as file:
    raw_data = file.read().strip()

entities = raw_data.split("\n\n")

print("\nACQUISITION GROWTH REPORT")
print("=" * 50)

for entity in entities:
    lines = entity.split("\n")

    data = {}

    for line in lines:
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip()

    name = data.get("Entity", "Unknown")

    years = int(data.get("Years in operation", 0))

    # Employees
    emp_start, emp_current = data["Employees (start → current)"].split("→")
    emp_start = int(emp_start.strip())
    emp_current = int(emp_current.strip())

    emp_change, emp_pct = growth(emp_start, emp_current)

    # Market cap
    mkt_start, mkt_current = data["Market value (historical → current)"].split("→")
    mkt_start = parse_value(mkt_start)
    mkt_current = parse_value(mkt_current)

    mkt_change, mkt_pct = growth(mkt_start, mkt_current)

    print(f"\nEntity: {name}")
    print(f"Years in operation: {years}")

    print(f"\nEmployees:")
    print(f"  Start: {emp_start}")
    print(f"  Current: {emp_current}")
    print(f"  Growth: +{emp_change} ({emp_pct:.2f}%)")

    print(f"\nMarket Value:")
    print(f"  Start: {mkt_start:,.0f}")
    print(f"  Current: {mkt_current:,.0f}")
    print(f"  Growth: +{mkt_change:,.0f} ({mkt_pct:.2f}%)")

    print("-" * 50)

print("\nDONE")