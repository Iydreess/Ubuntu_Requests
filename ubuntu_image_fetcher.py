#!/usr/bin/env python3
"""
Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

This script embodies the Ubuntu philosophy: "I am because we are"
by connecting to the global community of the internet, respectfully
fetching shared resources, and organizing them for later appreciation.

Author: Ubuntu Community Learner
License: MIT
"""

import requests
import os
from urllib.parse import urlparse
import time

def get_filename_from_url(url):
    """
    Extract filename from URL or generate one if not available.
    
    Args:
        url (str): The URL to extract filename from
        
    Returns:
        str: A valid filename for the image
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    # If no filename found in URL, generate one with timestamp
    if not filename or '.' not in filename:
        timestamp = int(time.time())
        filename = f"ubuntu_image_{timestamp}.jpg"
    
    return filename

def validate_url(url):
    """
    Basic URL validation to ensure it's properly formatted.
    
    Args:
        url (str): URL to validate
        
    Returns:
        bool: True if URL appears valid, False otherwise
    """
    return url.startswith(('http://', 'https://'))

def download_image(url, directory="Fetched_Images"):
    """
    Download an image from the given URL and save it to the specified directory.
    
    Args:
        url (str): URL of the image to download
        directory (str): Directory to save the image in
        
    Returns:
        tuple: (success: bool, message: str, filepath: str or None)
    """
    try:
        # Create directory if it doesn't exist (Ubuntu principle: Sharing)
        os.makedirs(directory, exist_ok=True)
        
        # Fetch the image with timeout and proper headers
        headers = {
            'User-Agent': 'Ubuntu-Image-Fetcher/1.0 (Educational Purpose)'
        }
        
        print(f"Connecting to: {url}")
        response = requests.get(url, timeout=30, headers=headers, stream=True)
        response.raise_for_status()  # Raise exception for bad status codes
        
        # Check if the response contains image data
        content_type = response.headers.get('content-type', '')
        if not content_type.startswith('image/'):
            return False, f"URL does not point to an image (Content-Type: {content_type})", None
        
        # Extract filename from URL or generate one
        filename = get_filename_from_url(url)
        filepath = os.path.join(directory, filename)
        
        # Save the image in binary mode (Ubuntu principle: Practicality)
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        
        # Get file size for confirmation
        file_size = os.path.getsize(filepath)
        
        return True, f"Successfully downloaded {file_size} bytes", filepath
        
    except requests.exceptions.Timeout:
        return False, "Connection timed out. The server took too long to respond.", None
    except requests.exceptions.ConnectionError:
        return False, "Connection failed. Please check your internet connection.", None
    except requests.exceptions.HTTPError as e:
        return False, f"HTTP error occurred: {e}", None
    except requests.exceptions.RequestException as e:
        return False, f"Request error: {e}", None
    except OSError as e:
        return False, f"File system error: {e}", None
    except Exception as e:
        return False, f"An unexpected error occurred: {e}", None

def main():
    """
    Main function implementing the Ubuntu Image Fetcher.
    Embodies Ubuntu principles: Community, Respect, Sharing, Practicality.
    """
    # Ubuntu-inspired welcome message
    print("=" * 60)
    print("        🌍 Welcome to the Ubuntu Image Fetcher 🌍")
    print("     A tool for mindfully collecting images from the web")
    print()
    print("  Ubuntu Wisdom: 'I am because we are' - ਮੈਂ ਇਸ ਲਈ ਹਾਂ ਕਿਉਂਕਿ ਅਸੀਂ ਹਾਂ")
    print("=" * 60)
    print()
    
    while True:
        # Get URL from user (Ubuntu principle: Community)
        url = input("Please enter the image URL (or 'quit' to exit): ").strip()
        
        if url.lower() in ['quit', 'exit', 'q']:
            print("\nThank you for using Ubuntu Image Fetcher!")
            print("Connection strengthened. Community enriched. 🙏")
            break
        
        # Validate URL format
        if not validate_url(url):
            print("✗ Invalid URL format. Please use http:// or https://")
            continue
        
        # Download the image (Ubuntu principles: Respect & Practicality)
        success, message, filepath = download_image(url)
        
        if success:
            filename = os.path.basename(filepath)
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to: {filepath}")
            print(f"✓ {message}")
        else:
            print(f"✗ Download failed: {message}")
        
        print("\nConnection strengthened. Community enriched.")
        print("-" * 40)
        
        # Ask if user wants to download another image
        another = input("\nWould you like to download another image? (y/n): ").strip().lower()
        if another not in ['y', 'yes']:
            print("\nThank you for using Ubuntu Image Fetcher!")
            print("May your journey be filled with shared knowledge and community spirit! 🌟")
            break

if __name__ == "__main__":
    # Check if requests library is available
    try:
        import requests
    except ImportError:
        print("❌ Error: The 'requests' library is not installed.")
        print("Please install it using: pip install requests")
        exit(1)
    
    main()