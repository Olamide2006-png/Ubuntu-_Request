import os
import requests
from urllib.parse import urlparse
import uuid

def download_image():
    # Prompt the user for the image URL
    image_url = input("Enter the image URL: ").strip()

    # Create the directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Fetch the image using requests
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)

        # Extract filename from URL
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)

        # Generate a unique name if filename is missing or invalid
        if not filename or '.' not in filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Define the full file path
        file_path = os.path.join(save_dir, filename)

        # Save the image in binary mode
        with open(file_path, "wb") as file:
            file.write(response.content)

        print(f"✅ Image successfully downloaded and saved as: {file_path}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL. Please include http:// or https://")
    except requests.exceptions.ConnectionError:
        print("❌ Failed to connect. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("❌ The request timed out. Try again later.")
    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if _name_ == "_main_":
    download_image()