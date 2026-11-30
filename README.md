# Web Scraping Projects

A collection of Python web scraping scripts built using `requests` and `BeautifulSoup` to extract, structure, and export data from websites into CSV files.

## Projects Included

### 1. Fake Jobs Scraper (`jobList.py`)
Extracts job listings from the [Real Python Fake Jobs]( https://realpython.github.io/fake-jobs/) practice site and exports them to `jobs.csv`.
- **Extracted Fields:** Job Title, Company Name, Location, Details URL, Apply URL
- **Output:** `jobs.csv`

### 2. Books Scraper (`books.py`)
Extracts book details from the [Books to Scrape]([https://toscrape.com](https://books.toscrape.com/)) sandbox website and exports them to `books.csv`.
- **Extracted Fields:** Book Title, Price, Star Rating
- **Output:** `books.csv`

## Project Structure
```text
├── jobList.py    # Scraper 1: Fake Jobs listings
├── jobs.csv      # Output data for Fake Jobs
├── books.py      # Scraper 2: Books to Scrape catalog
├── books.csv     # Output data for Books to Scrape
└── README.md     # Repository documentation
```

## Prerequisites
Make sure you have Python 3 installed, then install the required libraries:

```bash
pip install -r requirements.txt
```

## Usage
1. Clone the repository:
   ```bash
   git clone https://github.com/Priyanka200702/Web-scrapping.git
   cd Web-scrapping
   ```

2. Run the Fake Jobs scraper:
   ```bash
   python jobList.py
   ```

3. Run the Books scraper:
   ```bash
   python books.py
   ```

## Sample Outputs

### `jobs.csv`

| title | company | location | details | apply |
| :--- | :--- | :--- | :--- | :--- |
| Senior Python Developer | Payne, Roberts and Davis | Stewartbury, AA | `https://www.realpython.com` | `https://github.iojobs/senior-python-developer-0.html` |

### `books.csv`

| title | price | rating |
| :--- | :--- | :--- |
| A Light in the Attic | £51.77 | Three stars |
| Tipping the Velvet | £53.74 | One stars |


