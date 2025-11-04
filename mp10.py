import requests

# Step 2: Define generator function
def api_data_fetcher(base_url, page_size=10, max_pages=5):
    """
    Fetches paginated API data one page at a time.
    Stops automatically when no data is returned or max_pages reached.
    """
    page = 1
    while page <= max_pages:
        params = {"_page": page, "_limit": page_size}
        response = requests.get(base_url, params=params)
        response.raise_for_status()  # Raise error for bad responses

        data = response.json()

        # Stop when no more data
        if not data:
            print("✅ No more pages available. Stopping.")
            break

        print(f"\n📄 Fetching Page {page} (items {len(data)})...")
        yield data  # Yield one page at a time
        page += 1


# Step 3: Use the generator
def main():
    base_url = "https://jsonplaceholder.typicode.com/posts"

    print("🌐 Fetching paginated API data...\n")

    for page_data in api_data_fetcher(base_url, page_size=5, max_pages=3):
        for item in page_data:
            print(f"🧾 Post ID: {item['id']} | Title: {item['title']}")
        print("-" * 50)

    print("\n✅ Data fetching complete!")


if __name__ == "__main__":
    main()

