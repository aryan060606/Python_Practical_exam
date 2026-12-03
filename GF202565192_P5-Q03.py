"""
P5-Q03: Online Bookstore Price Scraper
Student: Aryan | Registration ID: GF202565192 | Group: P5

Scrapes books from pages 1 and 2 of Books to Scrape, processes prices and
ratings, exports a CSV, and plots average price by rating.

Run:
    pip install requests beautifulsoup4 pandas matplotlib
    python GF202565192_P5-Q03.py
"""

from pathlib import Path
import requests
from requests.exceptions import RequestException
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt


# Keep generated files beside this Python script.
OUTPUT_DIR = Path(__file__).resolve().parent
BASE_URL = "http://books.toscrape.com/catalogue/page-{}.html"
FALLBACK_FILE = OUTPUT_DIR / "books_sample.html"
CSV_FILE = OUTPUT_DIR / "books.csv"
CHART_FILE = OUTPUT_DIR / "average_price_by_rating.png"

# The website uses words for star ratings. Convert them into numeric values.
RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

GBP_TO_INR = 110.0

# Fallback HTML supplied in the practical question.
FALLBACK_HTML = """\
<article class="product_pod">
    <p class="star-rating Three"></p>
    <h3><a title="A Light in the Attic">A Light...</a></h3>
    <p class="price_color">£51.77</p>
    <p class="instock availability">In stock</p>
</article>
<article class="product_pod">
    <p class="star-rating One"></p>
    <h3><a title="Tipping the Velvet">Tipping...</a></h3>
    <p class="price_color">£53.74</p>
    <p class="instock availability">In stock</p>
</article>
<article class="product_pod">
    <p class="star-rating Five"></p>
    <h3><a title="Sapiens">Sapiens</a></h3>
    <p class="price_color">£54.23</p>
    <p class="instock availability">In stock</p>
</article>
"""


def parse_books(html):
    """Extract book details from one page of bookstore HTML."""
    soup = BeautifulSoup(html, "html.parser")
    books = []

    for book in soup.select("article.product_pod"):
        title_tag = book.select_one("h3 a")
        price_tag = book.select_one("p.price_color")
        rating_tag = book.select_one("p.star-rating")
        availability_tag = book.select_one("p.availability")

        # Skip incomplete product cards instead of crashing.
        if not all([title_tag, price_tag, rating_tag, availability_tag]):
            continue

        title = title_tag.get("title") or title_tag.get_text(strip=True)
        price_text = price_tag.get_text(strip=True)
        # Remove the currency symbol and convert the price to a float.
        price_gbp = float(
            price_text.replace("£", "").replace("Â", "").strip()
        )

        rating_word = next(
            (name for name in RATING_MAP if name in rating_tag.get("class", [])),
            None
        )
        if rating_word is None:
            continue

        availability = " ".join(availability_tag.get_text(" ", strip=True).split())

        books.append({
            "title": title,
            "price_gbp": price_gbp,
            "rating_word": rating_word,
            "rating": RATING_MAP[rating_word],
            "availability": availability,
            "price_inr": round(price_gbp * GBP_TO_INR, 2)
        })

    return books


def fetch_online_books():
    """Fetch and parse catalogue pages 1 and 2."""
    all_books = []

    for page_number in (1, 2):
        url = BASE_URL.format(page_number)
        print(f"Fetching page {page_number}: {url}")

        response = requests.get(url, timeout=10)
        response.raise_for_status()
        all_books.extend(parse_books(response.text))

    if not all_books:
        raise ValueError("No book records were found on the requested pages.")

    return all_books


def load_fallback_books():
    """Save the question's fallback HTML and parse it."""
    FALLBACK_FILE.write_text(FALLBACK_HTML, encoding="utf-8")
    print(f"Fallback HTML saved to: {FALLBACK_FILE.name}")

    books = parse_books(FALLBACK_HTML)
    if not books:
        raise ValueError("Fallback HTML did not contain valid book records.")
    return books


def main():
    print("=" * 65)
    print("ONLINE BOOKSTORE PRICE SCRAPER - P5-Q03")
    print("=" * 65)

    try:
        records = fetch_online_books()
        data_source = "Live website (pages 1 and 2)"
        print("\nWebsite data fetched successfully.")
    except RequestException as error:
        print("\nNetwork error:", error)
        print("Website could not be reached. Continuing with the supplied fallback data.")
        records = load_fallback_books()
        data_source = "Question-provided fallback HTML"
    except ValueError as error:
        print("\nData retrieval issue:", error)
        print("Continuing with the supplied fallback data.")
        records = load_fallback_books()
        data_source = "Question-provided fallback HTML"

    # Create a DataFrame and ensure numeric columns have numeric data types.
    df = pd.DataFrame(records)
    df["price_gbp"] = pd.to_numeric(df["price_gbp"])
    df["price_inr"] = pd.to_numeric(df["price_inr"])
    df["rating"] = pd.to_numeric(df["rating"])

    # Export all extracted book records to CSV.
    df.to_csv(CSV_FILE, index=False, encoding="utf-8-sig")

    # Calculate mean GBP price for each numerical star rating.
    average_by_rating = (
        df.groupby("rating", as_index=False)["price_gbp"]
        .mean()
        .rename(columns={"price_gbp": "average_price_gbp"})
    )

    # Find the record with the highest GBP price.
    most_expensive = df.loc[df["price_gbp"].idxmax()]

    print("\nDATA SOURCE:", data_source)
    print("\nBOOK DETAILS")
    print(df.to_string(index=False))

    print("\nAVERAGE PRICE PER RATING (GBP)")
    print(average_by_rating.to_string(index=False, formatters={
        "average_price_gbp": lambda value: f"£{value:.2f}"
    }))

    print("\nMOST EXPENSIVE BOOK")
    print(f"Title: {most_expensive['title']}")
    print(f"Price: £{most_expensive['price_gbp']:.2f}")
    print(f"Price in INR: ₹{most_expensive['price_inr']:.2f}")
    print(f"Rating: {int(most_expensive['rating'])} stars")

    # Create a bar chart of average GBP price by rating.
    plt.figure(figsize=(8, 5))
    plt.bar(
        average_by_rating["rating"].astype(str),
        average_by_rating["average_price_gbp"]
    )
    plt.title("Average Book Price by Star Rating")
    plt.xlabel("Star Rating")
    plt.ylabel("Average Price (GBP)")
    plt.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig(CHART_FILE, dpi=300)
    plt.close()

    print("\nOUTPUT FILES")
    print(f"CSV file: {CSV_FILE.name}")
    print(f"Chart: {CHART_FILE.name}")
    print(f"Total books processed: {len(df)}")
    print("\nProgram completed successfully.")


if __name__ == "__main__":
    main()
