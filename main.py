import requests
import csv
from datetime import date

API_URL = "https://openlibrary.org/search.json"  # Replace with your chosen API endpoint


def fetch_data(author):
    """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""
    try:
        response = requests.get(API_URL, params={"author": author, "limit": 10}, timeout=20)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []


def process_data(data):
    """Extract the selected fields from the API response."""
    cleaned = []

    for doc in data["docs"]:
        if not isinstance(doc, dict):
            print("Skipped an unusable API record.")
            continue

        cleaned.append({
            "title": doc.get("title"),
            "author": doc.get("author_name"),
            "year": doc.get("first_publish_year"),
            "editions": doc.get("edition_count")
        })

    return cleaned

def clean_integer(value):
    """Convert valid whole numbers to integers."""
    if isinstance(value, bool):
        return None

    try:
        number = int(value)
    except (ValueError, TypeError, OverflowError):
        return None

    if isinstance(value, float) and value != number:
        return None

    return number

def clean_data(records):
    """Clean and normalize book information."""
    cleaned = []

    for record in records:
        title = record.get("title")

        if isinstance(title, str) and title.strip():
            title = title.strip()
        else:
            title = "Not available"

        if title.lower() == "n/a":
            title = "Not available"

        author = record.get("author")

        if isinstance(author, list):
            names = []

            for name in author:
                if isinstance(name, str) and name.strip():
                    if name.strip().lower() != "n/a":
                        names.append(name.strip())

            author = ", ".join(names)

        elif isinstance(author, str):
            author = author.strip()
        else:
            author = ""

        if not author or author.lower() == "n/a":
            author = "Not available"

        year = clean_integer(record.get("year"))

        if year is not None:
            if year <= 0 or year > date.today().year:
                year = None

        editions = clean_integer(record.get("editions"))

        if editions is not None:
            if editions < 0:
                editions = None

        if (
            title == "Not available"
            and author == "Not available"
            and year is None
            and editions is None
        ):
            print("Skipped a record with no usable information.")
            continue

        cleaned.append({
            "title": title,
            "author": author,
            "year": year,
            "editions": editions
        })

    return cleaned

def display_results(results):
    """Print results to the terminal in a readable format."""
    for result in results:
        print(f"Title: {result["title"]}")
        print(f"Author: {result["author"]}")
        print(f"Year: {result["year"]}")
        print(f"Editions: {result["editions"]}")
        print()

def export_to_csv(records, filename):
    """Export cleaned book records to a CSV file."""

    fieldnames = ["title", "author", "year", "editions"]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    print(f"Results exported to {filename}")

def main():
    author = input("Enter and author's name: ").strip()

    if not author:
        print("Please enter an author's name.")
        return
    
    data = fetch_data(author)
    
    if not data:
        return

    records = process_data(data)
    records = clean_data(records)

    if not records:
        print("No books found.")
        return
    
    display_results(records)
    export_to_csv(records, "books.csv")


if __name__ == "__main__":
    main()