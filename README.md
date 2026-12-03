# 📚 Online Bookstore Price Scraper

A Python-based web scraping project developed as part of the **Python Application Programming – End-Term Practical Examination (P5-Q03)** at Shoolini University.

The project extracts book information from [Books to Scrape](https://books.toscrape.com/), processes prices and ratings, performs data analysis using Pandas, and visualizes average book prices using Matplotlib.

---

## 📌 Project Information

| Detail | Information |
|---|---|
| Student Name | Aryan |
| Registration ID | GF202565192 |
| University | Shoolini University |
| Programme | B.Tech CSE (AI) |
| Subject | Python Application Programming |
| Course Code | CSU1162 / CSU1162P |
| Group | P5 |
| Question Set | P5-Q03 |

## 🎯 Project Objective

The objective of this project is to develop an automated web scraper that collects book information from an online bookstore and performs basic data analysis.

The application scrapes the first two catalogue pages and extracts:

- Book Title
- Book Price (GBP)
- Star Rating
- Availability Status

It then converts the extracted information into structured data, calculates average prices according to ratings, identifies the most expensive book, and generates a visualization.

## ✨ Key Features

- **Web Scraping:** Extracts book information using Requests and BeautifulSoup.
- **Rating Conversion:** Converts star-rating words into numerical values using a Python dictionary.
- **Currency Conversion:** Converts GBP prices into INR using a fixed rate of ₹110 per GBP.
- **Data Processing:** Organizes scraped information using Pandas DataFrames.
- **Statistical Analysis:** Calculates average prices for each rating.
- **Price Comparison:** Identifies the most expensive book.
- **Data Export:** Saves processed information into a CSV file.
- **Data Visualization:** Generates a bar chart using Matplotlib.
- **Exception Handling:** Handles network failures and uses fallback HTML data when the website is unavailable.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Requests | Sending HTTP requests |
| BeautifulSoup | HTML parsing and web scraping |
| Pandas | Data processing and analysis |
| Matplotlib | Data visualization |
| Dictionaries | Mapping star ratings |
| Exception Handling | Managing network errors |

## 📂 Project Structure

```text
Python_Practical_exam/
│
├── GF202565192_P5-Q03.py
│
├── books_sample.html
│
├── books.csv
│
├── average_price_by_rating.png
│
├── P5-Q03_Practical_Submission_Report.pdf
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/aryan060606/Python_Practical_exam.git
```

### 2. Navigate to the Project Directory

```bash
cd Python_Practical_exam
```

### 3. Install Required Libraries

```bash
pip install requests beautifulsoup4 pandas matplotlib
```

### 4. Run the Python Program

```bash
python GF202565192_P5-Q03.py
```

## 📊 Output and Results

The program generates the following outputs:

| Output File | Description |
|---|---|
| `books.csv` | Extracted and processed book records |
| `average_price_by_rating.png` | Bar chart of average prices by star rating |
| `books_sample.html` | Fallback HTML data used during network failures |

### Sample Analysis (Fallback Dataset)

The following results are based on the three fallback records supplied in the practical question.

| Book Title | Rating | Price (GBP) |
|---|---:|---:|
| A Light in the Attic | 3 Stars | £51.77 |
| Tipping the Velvet | 1 Star | £53.74 |
| Sapiens | 5 Stars | £54.23 |

**Average Price by Rating**

| Rating | Average Price |
|---|---:|
| 1 Star | £53.74 |
| 3 Stars | £51.77 |
| 5 Stars | £54.23 |

**Most Expensive Book:** Sapiens

**Price:** £54.23 (₹5,965.30)

> Note: These are fallback results, not live website results. When the website is accessible, the program retrieves data from both catalogue pages and calculates the results dynamically.

## 🔄 Program Workflow

```text
Start
  |
  v
Import Required Libraries
  |
  v
Fetch Bookstore Web Pages
  |
  v
Parse HTML Using BeautifulSoup
  |
  v
Extract Book Information
  |
  v
Convert Ratings and Prices
  |
  v
Create Pandas DataFrame
  |
  v
Calculate Average Prices
  |
  v
Find Most Expensive Book
  |
  v
Export CSV and Generate Chart
  |
  v
End
```

If a network error occurs, the program catches the exception and processes the supplied fallback HTML instead.

## 🧠 Concepts Demonstrated

This practical demonstrates the following Python programming concepts:

1. Web Scraping
2. HTTP Requests and Responses
3. HTML Parsing
4. Python Dictionaries
5. Functions and Modular Programming
6. Exception Handling
7. Pandas DataFrames
8. Data Grouping and Aggregation
9. CSV File Handling
10. Data Visualization

## 👨‍💻 Author

**Aryan**

B.Tech Computer Science and Engineering (AI)  
Shoolini University

- GitHub: [@aryan060606](https://github.com/aryan060606)
- Repository: [Python_Practical_exam](https://github.com/aryan060606/Python_Practical_exam)

---
