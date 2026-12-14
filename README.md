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


## Extension Track — Option B: Data Cleaning and CSV Export

The second part of this project focuses on cleaning and normalizing book data before exporting it to a CSV file using csv.DictWriter.

## Data Cleaning Decisions

### Title
- Remove unnecessary whitespace.
- Replace missing, empty, or invalid titles with "Not available".
- Preserve original spelling and capitalization.

### Author
- Convert lists of author names into a single string.
- Separate multiple authors with commas.
- Remove invalid entries from author lists.
- Replace missing author information with "Not available".

### Publication Year
- Convert valid whole numbers and numerical strings to integers.
- Treat nonpositive years, future years, and invalid values as missing.
- Use datetime to determine the current year.
- Display missing values as "Not available" and leave them blank in the CSV file.

### Edition Count
- Convert valid whole numbers and numerical strings to integers.
- Treat negative numbers, fractional numbers, and invalid values as missing.
- Leave missing numerical values blank rather than replacing them with zero.

### Record Filtering
- Preserve incomplete records when they contain usable information.
- Exclude entries that are not dictionaries or contain no usable information.
- Preserve repeated titles because there is insufficient information to determine whether they are genuine duplicates.

I chose to preserve incomplete records whenever possible to avoid unnecessarily excluding information or introducing bias into the dataset. Missing information is identified rather than inferred or invented.

## CSV Export

After a successful search with usable results, the program automatically exports the cleaned book records to books.csv.

The CSV contains four columns: title, author, year, and editions.

Each successful export replaces the previous CSV file. A sample CSV file is included in this repository.

## Standard Library Usage

- csv: Exports cleaned records using DictWriter.
- datetime: Determines the current year for publication year validation.

## Video Demonstration

Final Project Video Demonstration
https://www.loom.com/share/118552d385984982b4f643de4b3ee8d7