# Quotes Scraper

A beginner-friendly Python project that collects quotes and their authors from [Quotes to Scrape](https://quotes.toscrape.com/). It follows the website's pages, saves the results in a text file, and reports how many quotes it collected.

## What it collects

- Quote text
- Author name

## Requirements

- Python 3
- `requests`
- `beautifulsoup4`

## Setup

Install the required libraries:

```bash
python -m pip install requests beautifulsoup4
```

If you use a virtual environment on Windows, you can install them with:

```powershell
.\.venv\Scripts\python.exe -m pip install requests beautifulsoup4
```

## Run the scraper

Run the Python file containing the scraper code. For example:

```bash
python code.py
```

With the Windows virtual environment:

```powershell
.\.venv\Scripts\python.exe .\code.py
```

The script creates `quotes.txt` in the current project folder. Each line contains an author's name and one quote. It also prints the number of quotes collected.

## Dataset fields

| Field | Description |
|---|---|
| Author | Name of the person credited with the quote |
| Quote | The text of the quote |

## Notes

This project uses a practice website intended for learning web scraping. Check a website's terms and collection rules before scraping other sites.
