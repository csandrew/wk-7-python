import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract filename from URL, or generate one if not available."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:  # Default fallback
        filename = "downloaded_image.jpg"
    return filename

def is_duplicate(file_path, content):
    """Check if file already exists with same hash to prevent duplicates."""
    if not os.path.exists(file_path):
        return False
    
    # Compare hash of existing file with new content
    with open(file_path, "rb") as f:
        existing_hash = hashlib.md5(f.read()).hexdigest()
    new_hash = hashlib.md5(content).hexdigest()
    return existing_hash == new_hash

def download_image(url, directory="Fetched_Images"):
    """Download a single image with precautions and error handling."""
    try:
        os.makedirs(directory, exist_ok=True)

        # Fetch the image with safety headers
        headers = {
            "User-Agent": "UbuntuFetcher/1.0 (Respectful Client)"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Check HTTP headers before saving
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipping {url} (not an image, content-type={content_type})")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join(directory, filename)

        # Prevent duplicate downloads
        if is_duplicate(filepath, response.content):
            print(f"⚠ Duplicate skipped: {filename}")
            return

        # Save image
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get one or multiple URLs from user
    urls = input("Please enter one or more image URLs (comma-separated): ").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        download_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
