
def count_file_content(filename):
    try:
        with open(filename, "r") as file:
            content = file.read()

            total_characters = len(content)
            total_words = len(content.split())
            total_lines = len(content.splitlines())

            print("Total characters:", total_characters)
            print("Total words:", total_words)
            print("Total lines:", total_lines)

    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")

    except PermissionError:
        print(f"Error: Permission denied for '{filename}'.")

    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    filename = input("Enter filename: ")
    count_file_content(filename)
