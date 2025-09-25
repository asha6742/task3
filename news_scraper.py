import requests
from bs4 import BeautifulSoup

def scrape_headlines(url, tag="h2", output_file="headlines.txt"):

    try:
        # Step 1: Fetch HTML
        response = requests.get(url)
        response.raise_for_status()  # raise error if request fails

        # Step 2: Parse HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Step 3: Extract headlines
        headlines = soup.find_all(tag)
        titles = [h.get_text(strip=True) for h in headlines if h.get_text(strip=True)]

        # Step 4: Save to file
        with open(output_file, "w", encoding="utf-8") as f:
            for i, title in enumerate(titles, 1):
                f.write(f"{i}. {title}\n")

        print(f" {len(titles)} headlines saved to {output_file}")

    except Exception as e:
        print(" Error:", e)


# Example usage
if __name__ == "__main__":
    scrape_headlines("https://www.bbc.com/news", tag="h2", output_file="headlines.txt")
