from importables.spelunking import is_valid_int as vlad

# Warmup 2: Safe Division
# Ask the user for two numbers. Compute the result of dividing the first by the second. Use try/except ZeroDivisionError to catch division by zero and print a friendly message instead of crashing. The example sessions below show the format for two different inputs — your numbers and message wording might differ:
# Enter the numerator: 10
# Enter the denominator: 0
# Can't divide by zero — please try a non-zero denominator.
# Enter the numerator: 10
# Enter the denominator: 4
# 10.0 ÷ 4.0 = 2.5
# Save as: warmup2.py


# user inputs
def main():
    top: int = vlad(ghosttext="Enter the numerator: ")
    bot: int = vlad(ghosttext="Enter the denominator: ")

    # AI Agent provided examples for assert since docs were shart.
    assert isinstance(top, int), f"Expected int for top, got {type(top).__name__}"
    assert isinstance(bot, int), f"Expected int for bot, got {type(bot).__name__}"

    try:
        print(f"{top} / {bot} = {top / bot}")
    except ZeroDivisionError as e:
        print(f"You Can't Do '{top} / {bot}': {e}")


# AI Agent provided examples for assert since docs were shart.
def divide(top: int, bot: int) -> float:
    return top / bot


assert divide(10, 4) == 2.5, "10 divided by 4 should be 2.5"
assert divide(10, 2) == 5.0, "10 divided by 2 should be 5.0"
assert divide(-8, 4) == -2.0, "Negative numerator should give negative result"
assert divide(0, 5) == 0.0, "0 divided by anything non-zero should be 0.0"


# if __name__ == "__main__":
#     main()
