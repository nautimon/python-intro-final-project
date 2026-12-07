# Open Library Book Explorer

A Python command-line application that allows users to search for books by author. The program retrieves book information from Open Library and displays the title, author, first publication year, and number of editions.

## API

This project uses the [Open Library Search API](https://openlibrary.org/dev/docs/api/search).

The API is publicly accessible and does not require an API key.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/nautimon/python-intro-final-project.git
   cd python-intro-final-project
   git switch week-10-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   For Windows:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py
```

When the program runs, the user is prompted to enter an author's name. The program retrieves up to 10 matching book records and displays their information in a readable format.

## CLI Interactions

- **Search by author:** Enter an author's name or surname to retrieve matching books.
- **View book information:** Display each book's title, author, first publication year, and edition count.
- **Empty input:** Display a message asking the user to enter an author's name.
- **No matching results:** Inform the user that no books were found.
- **API errors:** Display an error message if the API request fails.

To perform another search, run the program again.
