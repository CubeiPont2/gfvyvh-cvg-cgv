# Ask the user for the input file
input_file = input("Enter the path to your text file: ")
output_file = input("Enter the path for the output file: ")

try:
    with open(input_file, 'r') as f:
        lines = f.readlines()  # Read all lines into a list

    # Add a comma at the end of each line and remove any existing newline characters
    modified_lines = [line.rstrip('\n') + ',' for line in lines]

    # Write the modified lines to the output file
    with open(output_file, 'w') as f:
        for line in modified_lines:
            f.write(line + '\n')

    print(f"Processed lines saved to {output_file}")

except FileNotFoundError:
    print("File not found. Please check the path and try again.")
