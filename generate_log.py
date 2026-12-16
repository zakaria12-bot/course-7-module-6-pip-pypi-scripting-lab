from datetime import datetime

import requests


def generate_log(data):
    """Write each item in data to a dated log file."""
    # Step 1: validate input
    if not isinstance(data, list):
        raise ValueError("data must be a list")

    # Step 2: build the filename from today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Step 3: write one entry per line
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # Step 4: confirm
    print(f"Log written to {filename}")
    return filename


def fetch_data():
    """Fetch a sample post from a public API."""
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1", timeout=10
    )
    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    generate_log(["User logged in", "User updated profile", "Report exported"])
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))
