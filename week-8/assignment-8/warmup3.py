# region prompt
# AI Prompt: Scaffold Removal
# Try writing a defensive version of this function on your own:

# def get_first_item(items):
#     return items[0]
# This crashes if items is None, if it's empty, or if it's not a list at all. Your goal:

# Add guard clauses for None and an empty list
# Return a meaningful message or None in each failure case
# Then try it:

# print(get_first_item(None))     # should not crash
# print(get_first_item([]))       # should not crash
# print(get_first_item([42, 7]))  # should return 42
# If you get stuck, ask an AI chatbot:

# "I'm learning guard clauses in Python. My function get_first_item(items) crashes when items is None or empty. Can you give me two hints for how to add guard clauses — without giving me the solution?"
# endregion prompt
# region understanding?
def understanding() -> None:

    item_list: list[int] = [1, 2, 3]
    print("\ntest 42,7")
    print(get_first_item(items=[42, 7]))

    print("\ntest None")
    print(get_first_item(items=None))

    print("\ntest [str, str]")
    print(get_first_item(items=["abc", "123"]))

    print("\ntest []")
    print(get_first_item(items=["abc", "123"]))

    print("\ntest var item_list")
    print(get_first_item(items=item_list))

    print("\ntest pass tuple()")
    print(get_first_item(items=(10, 20)))


def get_first_item(items):
    if items is None:
        return "'items' can not be 'None'"
    if items == []:
        return "'items' can not be an empty list '[]'"
    if not isinstance(items, list):
        return "'items' must be a of the class list"
    return items[0]


# assert item_list != None, "'items' can not be None"
# assert item_list != [], "'items' can not be empty list '[]'"
# assert get_first_item(items=None), (
#     "'get_first_item' can not be passed 'None' for the parameter 'items'"
# )

# endregion understanding?
# region assignment
# region assignment prompt

# Warmup 3: Handle a Missing File
# Write a script that attempts to open ../data/missing.txt (this file does not exist). Use try/except FileNotFoundError to catch the error and print a helpful message rather than a traceback. The example below shows the format — your message wording might differ:


# Error: "missing.txt" was not found. Please check the file path and try again.
# Save as: warmup3.py
# endregion assignment prompt
# region assignment function(s)
def open_error_example() -> None:
    try:
        with open(file="../data/missing.txt", mode="r", encoding="utf-8") as file:
            content: str = file.read()
            print(content)
    except FileNotFoundError as e:
        print(f"An error occurred: {e}")
    else:
        print("File read successfully.")


def main() -> None:
    open_error_example()


# endregion assignment function(s)

# region main
if __name__ == "__main__":
    main()
# endregion main

# endregion assignment
