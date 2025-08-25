# File Read & Write Challenge 

# Read content from input.txt
with open("input.txt", "r") as infile:
    content = infile.read()

# Modify content (make it uppercase)
modified_content = content.upper()

# Write modified content into output.txt
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("File modified and saved as output.txt")
