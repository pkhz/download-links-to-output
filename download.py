from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import requests
from tqdm import tqdm

BASE_URL = "" #add base url here if path url of links not have domain name, e.g. https://example.com
INPUT_FILE = "input.txt"
OUTPUT_DIR = Path("downloads")
OUTPUT_DIR.mkdir(exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# Read URLs
with open(INPUT_FILE, "r", encoding="utf-8") as f:
    urls = [line.strip() for line in f if line.strip()]
print("step ok!")
# Convert relative URLs to absolute
urls = [
    BASE_URL + u if u.startswith("/") else u
    for u in urls
]
print("step ok!")

def download(url):
    filename = Path(url).name
    outfile = OUTPUT_DIR / filename

    if outfile.exists():
        return

    try:
        r = requests.get(url, headers=HEADERS, timeout=30)
        r.raise_for_status()

        with open(outfile, "wb") as f:
            f.write(r.content)

    except Exception as e:
        print(f"\nFailed: {url}\n{e}")


with ThreadPoolExecutor(max_workers=16) as executor:
    list(tqdm(executor.map(download, urls), total=len(urls)))

print("done!")