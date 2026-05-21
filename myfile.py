


# Path to txt file
txt_file_path = "./words.txt"

# Create sample txt file if it doesn't exist

# Read the txt file
with open(txt_file_path, "r") as file:
    content = file.read()

# Print contents
print("File Contents:")
print(content)
