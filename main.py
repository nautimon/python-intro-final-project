import requests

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
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    cleaned = []

    for doc in data["docs"]:

        cleaned.append({
            "title": doc.get("title"),
            "author": doc.get("author_name"),
            "year": doc.get("first_publish_year"),
            "editions": doc.get("edition_count"),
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

def main():
    author = input("Enter and author's name: ").strip()

    if not author:
        print("Please enter an author's name.")
        return
    
    data = fetch_data(author)
    
    if not data:
        return

    records = process_data(data)

    if not records:
        print("No books found.")
        return
    
    display_results(records)


if __name__ == "__main__":
    main()