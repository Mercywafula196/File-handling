# file_handler.py

def read_and_modify_file(input_filename, output_filename):
    try:
        # Read from the original file
        with open(input_filename, 'r') as infile:
            content = infile.read()

        # Modify the content (Example: convert to uppercase)
        modified_content = content.upper()

        # Write to the new file
        with open(output_filename, 'w') as outfile:
            outfile.write(modified_content)

        print(f"✅ Successfully created '{output_filename}' with modified content.")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_filename}' does not exist.")
    except IOError:
        print(f"❌ Error: Could not read/write file(s).")


def main():
    # Ask the user for the filename to read
    input_filename = input("Enter the filename to read: ")
    output_filename = input("Enter the filename for the modified file: ")

    read_and_modify_file(input_filename, output_filename)


if __name__ == "__main__":
    main()
