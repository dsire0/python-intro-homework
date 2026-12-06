import csv
import logging
import os
from pathlib import Path

from importables import spelunking as sp

# region log
# Set log level for script
logging.basicConfig(
    filename="test.log",
    level=logging.WARNING,
    format="%(asctime)s:%(levelname)s:%(message)s",
)

# Create class Logger object as 'logger'
logger = logging.getLogger(name=__name__)

# Set log level for 'logger'
logger.setLevel(level=logging.WARNING)
# endregion log

# region instruction
# Part 2: Mini-Project — Defensive CSV Reader
# The file ../data/messy_data.csv contains a mix of valid and invalid rows. Each row should have three fields — name, category, and amount — but some rows have problems: missing values, non-numeric amounts, or extra columns.

# Write a script that reads this file defensively and produces a clean summary. Your program must:

# Wrap the file opening in try/except FileNotFoundError. If the file is missing, print an error message and stop.
# Read the file with csv.DictReader.
# Process each row inside a try/except block. Catch at minimum:
# ValueError — when amount can't be converted to float
# KeyError — in case a row is missing an expected column. Include this clause even if it never runs while you test: csv.DictReader usually fills a missing column with None instead of raising, so a KeyError may not come up with this data. Catching it is still good defensive practice.
# Collect successfully parsed rows into a list of dictionaries.
# Print a summary at the end:
# === CSV Report ===
# Rows attempted:  14
# Rows parsed:      9
# Rows skipped:     5

# Skipped rows:
#   Row 3: ValueError — could not convert '' to float
#   Row 5: ValueError — could not convert 'not_a_number' to float
#   Row 7: extra column detected — skipped
#   Row 11: ValueError — could not convert '' to float
#   Row 13: ValueError — could not convert 'fifteen' to float

# Clean data:
#   Alice | Food | $12.50
#   Bob | Transport | $8.75
#   ...
# Hint 1: You can track skipped rows by storing a description of each failure, then printing them at the end. Use enumerate(reader, start=1) to get row numbers as you loop, so your first data row is row 1 like the example above.

# Hint 2: csv.DictReader handles extra fields by storing them under a None key rather than raising an exception, so you will need to check if None in row as a separate guard before the try/except.

# Save as: mini_project.py
# endregion instruction


def stringput_to_pathlib(stringput: str) -> Path:
    pathlib: Path = Path() / "week-8" / "data" / stringput
    logger.debug(msg=f"Generated pathlib: {pathlib}")
    logger.debug(msg=f"Path exists:       {pathlib.exists()}")
    logger.debug(msg=f"Is dir:            {pathlib.is_dir()}")
    logger.debug(msg=f"Is file:           {pathlib.is_file()}")
    return pathlib


def stringput_to_path(stringput: str) -> str:
    """Generate a valid path to an object via 'import os'

    Args:
        filename (str): filename + extension.
        E.x. 'messy_data.csv' is good. 'messy_data' is bad

    Returns:
        str: an untested var path: str
    """
    path: str = os.path.join(".", "week-8", "data", stringput)
    logger.debug(msg=f"Generated path: {path}.")
    return path


# Wrap the file opening in try/except FileNotFoundError
def path_lib_to_raw_rows(
    path_lib: str | Path,
) -> tuple[list[dict[str, str | float]], list[str]]:  # path_to_open
    """
    ugh
    ```python

    Args:
        path_lib (str | Path): _description_

    Returns:
        tuple[list[dict[str, str | float]], list[str]]:
    ```
    Note:
    #### typehint == tuple[list[dict[str, str | float]], list[str]] | None:
    ### The f***!? Why ' | None'?

    Apparently when no return is specified, the function implicitly returns 'None'.
    I dislike seeing | None in my typehint; it drives me up a fracking wall. I don't want 'None' to be an option.
    So it has to be raised to the caller so main() can handle the error.
    For that to work, when the error is raised, main needs to have it's own method to handle the error.
    However, it becomes redundant if I do it that way.

    I can just have main handle the exception directly without baking the try except block into the definition.
    Then which method is better?: Handle in the function/method or main()
    No idea. I don't know the edge cases, computational expenditure for each approach, PEP or much else.
    I mainly rely on Ruff showing a warning for me to then read more about it.
    #### For example:
    #### [Ruff useless-try-except](https://docs.astral.sh/ruff/rules/useless-try-except/#useless-try-except-try203)
    """
    with open(file=path_lib, mode="r", encoding="utf-8") as file:
        reader: csv.DictReader[str] = csv.DictReader(file)
        clean_rows: list[dict[str, str | float]] = []
        skipped_rows: list[str] = []

        for index, row in enumerate(reader, start=1):
            if None in row:
                skipped_rows.append(f"Row {index}: extra column detected — skipped")
                continue
            try:
                clean_row: dict[str, str | float] = {
                    "name": row["name"],
                    "category": row["category"],
                    "amount": float(row["amount"]),
                }
                clean_rows.append(clean_row)
                # print(f"writing row {row}")
            except KeyError as e:
                skipped_rows.append(f"Row {index}: KeyError — missing column {e}")
            except ValueError:
                skipped_rows.append(
                    f"Row {index}: ValueError — could not convert '{row['amount']}' to float"
                )
        return clean_rows, skipped_rows

        # if row["amount"]
        # Take what is read and return to another function that creates a list of dicts or directly here with a list comprehension
        # finally:
        # print(result)


# except FileNotFoundError as e:
#     # print(f"An error occurred: {e}")
#     raise
# except TypeError as e:
#     # print(f"An error occurred: {e}")
#     raise


def raw_rows_to_typed_rows(
    target_column: str, raw_rows: list[dict[str, str | float]], set_type: type
) -> list[dict[str, str | float]]:
    return sp.lod_change_type(
        target_column=target_column, raw_rows=raw_rows, set_type=set_type
    )

    # try:
    #     typed_row: dict[str, str | float] = {
    #         **row,
    #         "amount": float(row["amount"]),
    #     }

    # except ValueError as e:
    #     logger.debug(msg=e)
    # else:


# Use len for list to count items in it
# region main
def main() -> None:
    # region debug calls
    # print(logging)
    # _ = generate_pathlib_to_(filename="messy_data.csv")
    # sp.lod_change_type()
    # endregion debug calls
    pathlib: str | Path = stringput_to_pathlib(stringput="messy_data.csv")
    try:
        result: tuple[list[dict[str, str | float]], list[str]] = path_lib_to_raw_rows(
            path_lib=pathlib
        )
        clean_rows, skipped_rows = result
    except FileNotFoundError as e:
        print(f"An error occurred: {e}")
    except TypeError as e:
        print(f"An error occurred: {e}")
    else:
        rows_parsed: int = len(clean_rows)
        rows_skipped: int = len(skipped_rows)
        rows_attempted: int = rows_parsed + rows_skipped

        print("=== CSV Report ===")
        print(f"Rows attempted: {rows_attempted:>3}")
        print(f"Rows parsed:    {rows_parsed:>3}")
        print(f"Rows skipped:   {rows_skipped:>3}")

        print("\nSkipped rows:")
        for msg in skipped_rows:
            print(f"    {msg}")

        print("\nClean data:")
        for row in clean_rows:
            print(
                f"    {row['name']:<5} | {row['category']:<10} | ${row['amount']:<5.2f}"
            )


if __name__ == "__main__":
    main()

# endregion main
