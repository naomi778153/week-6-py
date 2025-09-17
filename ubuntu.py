import requests
import os
import hashlib
from urllib.parse import urlparse

def get_filename_from_url(url):
    """Extract filename from URL or generate one if missing."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:  
        filename = "downloaded_image.jpg"
    return filename

def is_duplicate(filepath, content):
    """Check if the image already exists by comparing hashes."""
    if not os.path.exists(filepath):
        return False
    with open(filepath, "rb") as f:
        existing_hash = hashlib.md5(f.read()).hexdigest()
    new_hash = hashlib.md5(content).hexdigest()
    return existing_hash == new_hash

def fetch_image(url):
    """Download an image from a URL with safety checks."""
    try:
        # Fetch with headers (identify request respectfully)
        headers = {
            "User-Agent": "UbuntuFetcher/1.0 (Community Respectful Bot)"
        }
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()

        # Check if response is an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: {url} (Not an image, got {content_type})")
            return

        # Create directory if it doesn’t exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Extract filename
        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicates
        if os.path.exists(filepath) and is_duplicate(filepath, response.content):
            print(f"↺ Duplicate skipped: {filename}")
            return

        # Save the image
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error with {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred with {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Accept multiple URLs (space or comma separated)
    urls = input("Please enter image URL(s), separated by commas: ")
    urls = [u.strip() for u in urls.replace(" ", "").split(",") if u.strip()]

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
