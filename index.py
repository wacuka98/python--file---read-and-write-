# main.py

def modify_text(text):
    """Example modification: convert to uppercase and add line numbers."""
    lines = text.splitlines()
    modified_lines = [f"{i+1}: {line.upper()}" for i, line in enumerate(lines)]
    return "\n".join(modified_lines)


def file_read_write():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, "r") as f:
            content = f.read()

        modified_content = modify_text(content)

        new_filename = "modified_" + filename
        with open(new_filename, "w") as f:
            f.write(modified_content)

        print(f"File processed successfully! Modified file saved as '{new_filename}'.")

    except FileNotFoundError:
        print( "Error: The file does not exist.")
    except PermissionError:
        print("Error: You dont have permission to read this file.")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")

if __name__ == "__main__":
    file_read_write()
