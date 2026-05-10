from functions.get_file_content import get_file_content


content = get_file_content("calculator", "lorem.txt")

print("Lorem length:", len(content))
print(content[-80:])  # show truncation message


print("\nmain.py:")
print(get_file_content("calculator", "main.py"))


print("\npkg/calculator.py:")
print(get_file_content("calculator", "pkg/calculator.py"))


print("\n/bin/cat:")
print(get_file_content("calculator", "/bin/cat"))


print("\nmissing file:")
print(get_file_content("calculator", "pkg/does_not_exist.py"))