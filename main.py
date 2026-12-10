def count_file_content(filename):
    with open(filename, "r") as file:
        content = file.read()

        total_characters = len(content)
        total_words = len(content.split())
        total_lines = len(content.splitlines())

    print("Total characters:", total_characters)
    print("Total words:", total_words)
    print("Total lines:", total_lines)


if __name__ == "__main__":
    count_file_content("example.txt")
