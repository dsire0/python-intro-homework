"""
Option 1 — REST Countries
A database of every country in the world, with data on population, area, region, languages, capital city, and more.

Base endpoint: https://api.restcountries.com/countries/v5 (all countries, paged) or https://api.restcountries.com/countries/v5/region/{region} (one region, e.g. Europe)
API key: required. Use the same free key and RESTCOUNTRIES_API_KEY environment variable from Assignment 9, sent in an Authorization: Bearer ... header. The free plan allows 1,000 requests per month.
Note: The countries are inside the response at ["data"]["objects"], not at the top level. Each request returns at most 100 countries on the free plan, and there are about 250 in total, so fetching every country takes a few requests. A single region fits in one request.
CLI ideas: filter countries by region, find the largest or most populous country, compare two countries side by side
Option A: bar chart of the top 10 countries by population or area
Option B: export a clean CSV of country names, regions, populations, and areas
Docs: https://restcountries.com/docs/countries

REST Countries: Every request needs an API key, so the bare base URL returns a 401 error in the browser. To see the response shape without using your monthly requests, open this URL, which uses the API's public demo key:
https://api.restcountries.com/countries/v5?api-key=rc_live_demo&pretty
The demo key always returns one sample country (Canada) with every field, wrapped in the same data → objects structure a real request uses. It is not real query data, so use it only to learn the shape. Don't put your own key in a browser URL, because it gets saved in your browser history.
"""

# region rant
# I had Started to build out @restcountries-schema.py by hand, learning about the pydantic and typing modules.
# However, I ended up spending hours doing that instead of the actual project and it would need way to much time.
# So I asked an agent to extract the fields directly from https://restcountries.com/docs/countries#list and create the whole damn schema
# Why? Because severe ADHD makes searching 4 separate monitors crippling.
# Scenario, One monitor open on VS Code, One monitor open on extension "Context View", and two unused monitors
#     like peeking at a definition but the window tracks the object you are focused on.
#     Why? Because many functions lack clear explanations, overly technical, and opening it in my main vs code window swaps my tab.
# Alright so how the f*** do I write this query?
#     **Needs Example** Goes to restcountries.com/docts/countries#list on the third monitor.
#         Ugh. Are the examples in .JSON? errr.
# Me trying to setup the correct call for /countries/v5 I read:
#    "Returns a paginated list of all countries.
#     Defaults to limit=25; max limit is 100 on the free plan, or up to 500 on a paid plan.
#     Adding q or any searchable property as a query parameter narrows the list. See Search."
# Then curse as I have to open a new window to "Search" https://restcountries.com/docs/countries#search
#     Well... It's just q and {properties} in it's own sub section. Opens a new window the fourth monitor
# Cool. Making progress, I've got the basic information I need for making a call there.
# Now I open two more chrome tabs on the CTD's:
#     assignment page
#     lesson page
# Ok, so now I flip through the tabs and look at different monitors
#     But... what was I doing all this for?
#     Aha. Go ADHD! gotta write a query.
#         What window and chrome tab was that on again? *searches impotently for a bit*
# And so it goes for every step.
# endregion rant
# region assignment
import sys
from pathlib import Path
from typing import Any, TypedDict

import matplotlib.pyplot as plt

from importables.spelunking import api_rc, is_valid_int, try_get

BASE_URL = "https://api.restcountries.com/countries/v5"
FIELDS = "names.common,capitals,region,population,area"
LIMIT: int = 100
"""Max return amount per api request on the free plan"""


# region part-1
class CountrySummary(TypedDict):
    name: str
    capital: str
    region: str
    population: int
    area_k2: float


class QueryParams(TypedDict):
    response_fields: str
    offset: int
    limit: int


def main():
    api_key: str = api_rc()  # test for api key in env variable
    raw: list[dict[str, Any]] = fetch_countries(
        api_key=api_key
    )  # try_get countries return list of dicts
    countries: list[CountrySummary] = parse_countries(raw_countries=raw)  # Process
    print(f"Loaded {len(countries)} countries.")
    if countries:
        print(countries[0])
    try:
        while True:
            choice = menu()
            if choice == 1:
                search_by_name(countries)
            elif choice == 2:
                filter_by_region(countries)
            elif choice == 3:
                _ = top_ten(countries)
            elif choice == 4:
                result = top_ten(countries=countries, plot=True)
                if result is not None:
                    top, key = result
                    saved = plot_top_ten(top=top, key=key)  # pyright: ignore[reportArgumentType]
                    print(f"Chart saved to {saved}")
            elif choice == 5:
                print("Goodbye!")
                break
    except KeyboardInterrupt:
        print("\nGoodbye!")


def fetch_countries(
    api_key: str, fields: str = FIELDS, limit: int = LIMIT
) -> list[dict[str, Any]]:
    headers: dict[str, str] = {"Authorization": f"Bearer {api_key}"}
    offset: int = 0
    url = BASE_URL
    params: QueryParams = {
        "response_fields": fields,
        "offset": offset,  # offset=0 (countries 1–100) offset=100 (countries 101–200) offset=200 (countries 201–249)
        "limit": limit,  # Max of 100 of the 250 needed.
    }
    raw_countries: list[dict[str, Any]] = []
    more = True

    while more:
        # request the URL above, adding offset to the query string
        # add this page's ["data"]["objects"] to all_countries
        # read ["data"]["meta"]["more"], and add 100 to offset
        response = try_get(url=url, params=params, headers=headers)
        if response is None:
            sys.exit(1)  # raises HTTPError for 4xx or 5xx
        data = response.json()
        raw_countries.extend(data["data"]["objects"])  # countries is a list of dicts
        more = data["data"]["meta"]["more"]
        params["offset"] += limit
    return raw_countries


def parse_countries(raw_countries: list[dict[str, Any]]) -> list[CountrySummary]:
    summary: list[CountrySummary] = []
    for raw in raw_countries:
        capitals = raw.get("capitals") or []
        summary.append(
            CountrySummary(
                name=(raw.get("names") or {}).get("common", "Unknown"),
                capital=capitals[0].get("name", "N/A") if capitals else "N/A",
                region=raw.get("region", "Unknown"),
                population=raw.get("population", 0),
                area_k2=(raw.get("area") or {}).get("kilometers", 0),
            )
        )

    return summary


def format_country(c: CountrySummary) -> str:
    return (
        f"{c['name']} | Capital: {c['capital']} | Region: {c['region']} "
        f"| Pop: {c['population']:,} | Area: {c['area_k2']:,.0f} km^2"
    )


def menu() -> int:
    print(
        "\n=== Country Explorer ===\n",
        "1. Search by name\n",
        "2. Filter by region\n",
        "3. Top 10 by population or area\n",
        "4. Charted\n",
        "5. Quit",
    )
    while True:
        choice: int = is_valid_int(ghosttext="Choose an option (1-4): ")
        if 1 <= choice <= 4:
            return choice
        print("Please enter a number from 1 to 4.")


def search_by_name(countries: list[CountrySummary]) -> None:
    query: str = input("Enter country name: ").strip().lower()
    if not query:
        print("Search term cannot be empty.")
        return
    matches: list[CountrySummary] = [c for c in countries if query in c["name"].lower()]
    if not matches:
        print(f"No countries found matching '{query}'.")
        return
    for c in matches:
        print(format_country(c))


def filter_by_region(countries: list[CountrySummary]) -> None:
    region: str = input("Enter region (e.g. Europe): ").strip().lower()
    matches: list[CountrySummary] = [
        c for c in countries if c["region"].lower() == region
    ]
    matches.sort(key=lambda c: c["population"], reverse=True)
    if not matches:
        print(f"No countries found in '{region}'.")
        return
    for c in matches:
        print(format_country(c))


def top_ten(
    countries: list[CountrySummary], plot: bool = False
) -> list[CountrySummary] | None:
    choice: str = input("Sort by (population / area): ").strip().lower()
    if choice == "population":
        key = "population"
    elif choice == "area":
        key = "area_k2"
    else:
        print("Please enter 'population' or 'area'.")
        return

    top: list[CountrySummary] = sorted(countries, key=lambda c: c[key], reverse=True)[
        :10
    ]

    """ top: list[CountrySummary] = sorted(countries, key=lambda 
    for c in countries
        top c[population],
    reverse=True)[:10] """
    # Have to think backwards.
    if plot:
        return (top, key)  # pyright: ignore[reportReturnType]
    else:
        for index, value in enumerate(top, start=1):
            print(f"{index}. {format_country(c=value)}")


# endregion part-1


# region part-2
def plot_top_ten(top: list[CountrySummary], key: str) -> Path:
    output_path = Path(__file__).parent / f"top_10_{key}.png"
    label = "Population" if key == "population" else "Area (km²)"

    names = [c["name"] for c in top]
    values = [c[key] for c in top]

    plt.figure(figsize=(10, 6))
    plt.barh(y=names, width=values)
    plt.xlabel(label)
    plt.ylabel("Country")
    plt.title(f"Top 10 Countries by {label}")
    plt.ticklabel_format(style="plain", axis="x")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(fname=output_path, bbox_inches="tight")
    plt.show()
    plt.close()
    return output_path


# endregion part-2
# endregion assignment

if __name__ == "__main__":
    main()
