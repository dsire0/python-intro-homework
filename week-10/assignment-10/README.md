# Country Explorer CLI

An interactive command-line tool that fetches live country data and lets you search, filter by region, and rank the top 10 countries by population or area.

## API Used

- **REST Countries v5** (`https://api.restcountries.com/countries/v5`)
- Docs: https://restcountries.com/docs/countries
- Uses paginated requests (`limit=100`, advancing `offset` while `data.meta.more` is `True`) with `response_fields=names.common,capitals,region,population,area` and an `Authorization: Bearer <API_KEY>` header.

## Setup & Running

1. **Install dependencies** (from the repository root):

   ```bash
   uv sync
   # or with pip:
   pip install -r requirements.txt
   ```

2. **Set your API key** as an environment variable (never commit your key):

   ```powershell
   # PowerShell
   $env:RESTCOUNTRIES_API_KEY = "your_api_key_here"
   ```

   ```bash
   # macOS / Linux
   export RESTCOUNTRIES_API_KEY="your_api_key_here"
   ```

3. **Run the CLI** (from the repository root):

   ```bash
   uv run python week-10/assignment-10/main.py
   ```

## CLI Interactions

Data is fetched once on startup (3 API requests on the free plan), then served from memory through a menu loop:

1. **Search by name** — Case-insensitive partial match against country names (e.g. `land` matches Finland, Iceland, Ireland, etc.).
2. **Filter by region** — Lists all countries in a region (e.g. `Europe`, `Asia`, `Americas`) sorted from highest to lowest population.
3. **Top 10 by population or area** — Prompts for `population` or `area` and prints a numbered 1–10 ranking.
4. **Quit** — Exits cleanly (also handles `Ctrl+C` without a traceback).

Invalid menu choices, non-integers, empty search terms, unknown regions, and API/network errors are all handled with clear messages instead of crashing.
