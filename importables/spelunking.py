import csv
import logging
import os
import sys
from collections.abc import Mapping
from logging import Logger
from pathlib import Path
from typing import Any

import requests

logger: Logger = logging.getLogger(name=__name__)


# region pre-finals
def int_miner(cavelist: list[int], spelunking: int, printit: bool = True) -> None | int:
    """Search through a list and return an int.

    Args:
        cavelist (list): The list to search through
        spelunking (int): The integer to search for.
    """
    cap: int = len(cavelist) - 1
    match: bool = False
    mineshaft: int = 0
    minecart: int = 0

    # Look again when number is not found
    while not match:  # Will loop as long as match == false
        miner: int = spelunking  # miner accepts the task

        # loop through the list up to "cap"
        while mineshaft <= cap:
            minecart = cavelist[mineshaft]

            # region Debug
            # print(f"index: {mineshaft} = {numbers[mineshaft]}")
            # print("returned: " + minecart)
            # endregion Debug

            # Test for parity
            if miner == minecart and printit:
                match = True
                print(f'Found "{minecart}" at index {mineshaft}')
                return
            elif miner == minecart and not printit:
                match = True
                return mineshaft

            mineshaft += 1

        if not match and printit:
            print(f'Sadly, "{miner}" could not be found')
            match = True  # Ehhh
            return
        elif not match and not printit:
            return -1


def searchit(
    numbers: list[int], target: int | None = None, printit: bool = True
) -> None | int:
    searchterm: int = intput() if target is None else target
    searchresult: None | int = int_miner(numbers[0:], searchterm, printit)
    return searchresult


def intput() -> int:
    """Loops asking for input - checks if valid - returns the int if it passes.

    Two steps condensed into one try:except block

    Returns:
        int: a valid int unmodified
    """
    while True:
        intput: str = input("Enter an integer: ")
        try:
            num = int(intput)
            return num
        except ValueError:
            print(f"{intput} is not an integer. Try again.")


def is_valid_int(ghosttext: str = "Enter an integer: ") -> int:
    """Variant of intput: Loops asking for input - checks if valid - returns the int if it passes.

        Two steps condensed into one try:except block with optional customized greeting.
    Args:
        ghosttext (str, optional): Allows the greeting to be customized. Defaults to "Enter an integer".

    Returns:
        int: a valid int unmodified
    """
    while True:
        intput: str = input(f"{ghosttext}")
        try:
            num: int = int(intput)
            return num
        except ValueError:
            print(f"{intput} is not an integer. Try again.")


# Integers only
def bubbler(bubbles: list[int]) -> list[int]:
    swapplepop: bool = True
    while swapplepop:
        swapplepop = False
        for i in range(len(bubbles) - 1):
            left: int = bubbles[i]
            right: int = bubbles[i + 1]
            if left > right:
                bubbles[i] = right
                bubbles[i + 1] = left
                swapplepop = True
    return bubbles


# Compare list values against eachother, assignment only occurs if trialvalue < currentvalue
def findmin(numbers: list[int]) -> bool:
    """_summary_

    Args:
        numbers (list[int]): _description_

    Returns:
        bool: _description_
    """
    currentvalue: int = numbers[0]
    trialvalue: int = 0
    for trialvalue in numbers:
        # comparison
        print(
            f"trialva1lue < currentvalue : {trialvalue} < {currentvalue} : {trialvalue < currentvalue}"
        )
        currentvalue = trialvalue if trialvalue < currentvalue else currentvalue  # noqa

    print(f"The minimum value is {currentvalue}")
    return True


def findmax(numbers: list[int]) -> bool:
    currentvalue: int = numbers[0]
    trialvalue: int = 0
    for trialvalue in numbers:
        # comparison
        print(
            f"trialva1lue > currentvalue : {trialvalue} > {currentvalue} : {trialvalue > currentvalue}"
        )
        currentvalue = trialvalue if trialvalue > currentvalue else currentvalue  # noqa

    print(f"The maximum value is {currentvalue}")
    return True


def returnmin(numbers: list[int]) -> int:
    currentvalue: int = numbers[0]
    trialvalue: int = 0
    for trialvalue in numbers:
        # comparison
        # print(
        #     f"trialva1lue < currentvalue : {trialvalue} < {currentvalue} : {trialvalue < currentvalue}"
        # )
        currentvalue = trialvalue if trialvalue < currentvalue else currentvalue  # noqa

    # print(f"The minimum value is {currentvalue}")
    return currentvalue


def returnmax(numbers: list[int]) -> int:
    currentvalue: int = numbers[0]
    trialvalue: int = 0
    for trialvalue in numbers:
        # comparison
        # print(
        #     f"trialva1lue > currentvalue : {trialvalue} > {currentvalue} : {trialvalue > currentvalue}"
        # )
        currentvalue = trialvalue if trialvalue > currentvalue else currentvalue  # noqa

    # print(f"The maximum value is {currentvalue}")
    return currentvalue


def generate_local_paths():
    print(os.getcwd())
    print(Path.cwd())
    print(Path.resolve(Path.cwd()))


# region list_of_dict (lod)


# 'raw_rows' to converted 'typed_rows'
# Convert the amount field to float for each row.
# Creates a copy of raw_rows as typed_rows and returns typed_rows
def lod_change_type(
    target_column: str, raw_rows: list[dict[str, str | float]], set_type: type
) -> list[dict[str, str | float]]:
    typed_rows: list[dict[str, str | float]] = raw_rows.copy()
    for row in typed_rows:
        row[target_column] = set_type(row[target_column])

    # return the shallow copy
    return typed_rows  # pass this to food_filter


# 'raw_rows' to converted 'typed_rows'
# Convert the amount field to float for each row.
# Destructive - modified raw_rows in place
def lod_change_type_alt(
    target_column: str, raw_rows: list[dict[str, str | float]], set_type: type
) -> list[dict[str, str | float]]:
    for row in raw_rows:
        row[target_column] = set_type(row[target_column])
    return raw_rows


# 'typed_rows' to 'filtered_rows'
# Filter the list to only rows where category is "Food".
def food_filter(
    typed_rows: list[dict[str, str | float]], target_category: str = "Food"
) -> list[dict[str, str | float]]:
    # typed_rows is looped through, assigning the dict obj to row
    # from row lookup key "category" and pull value into memory then compare against target_category.
    # row: dict[str, str | float] - row being a dictionary.
    return [row for row in typed_rows if str(row["category"]) == target_category]


def open_file_mit_dictreader(path: str) -> list[dict[str, str | float]]:
    # Coding languages are so odd; Static statements represent active states.
    # Opens 'path' with a read only permission as an iterable 'obj'
    with open(file=path, mode="r", newline="", encoding="utf-8") as libre:
        expenses_list: list[dict[str, str | float]] = list(csv.DictReader(libre))
        return expenses_list


# endregion list_of_dict (lod)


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


# region requests


def try_get(
    url: str | bytes,
    params: Mapping[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 10.0,
) -> requests.Response | None:
    """wraps resquests.get() inside try_except and returns the response unmodified

        Args:
            url (str | bytes): url as a string. e.x. bobo: str = "https://yobobobobobobo.com"
            params (_t.UriType): parameters as a dict. Example:
            params: dict[str, float | bool] = {
                "latitude": 52.52,
                "longitude": 13.41,
                "current_weather": True,
    }

        Returns:
            requests.Response: returns the output of get() without modification
    """
    try:
        response = requests.get(
            url=url, params=params, headers=headers, timeout=timeout
        )
        response.raise_for_status()
        return response
    except requests.exceptions.RequestException as e:
        print(f"HTTPerror when trying to connect to {url}.\nError:\n{e}")
        return None


# endregion requests


# region API
def api_rc() -> str:
    """Attempts to pull the environment RESTCOUNTRIES_API_KEY and fails hard if not found.
    hardcoded os.environ.get("RESTCOUNTRIES_API_KEY"), no params to pass
    returns 'API_KEY' if found"""
    API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

    if not API_KEY:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        sys.exit()
    else:
        print("API key found.")
        return API_KEY


# endregion API
# endregion pre-finals
