# Path to txt file
txt_file_path = "./word3.txt"

# Read file
with open(txt_file_path, "r") as file:
    raw_data = file.read().strip()

# Split entities by blank lines
entities = raw_data.split("\n\n")

print("\nACQUISITION PROPOSAL DATA\n")
print("=" * 40)

for entity in entities:
    lines = entity.split("\n")
    
    data = {}
    for line in lines:
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip()

    print(f"\nEntity: {data.get('Entity', 'Unknown')}")
    print(f"Years in operation: {data.get('Years in operation', 'N/A')}")
    print(f"Employees: {data.get('Employees (start → current)', 'N/A')}")
    print(f"Market value: {data.get('Market value (historical → current)', 'N/A')}")

print("\n" + "=" * 40)