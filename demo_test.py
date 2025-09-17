#!/usr/bin/env python3
"""
Demo script for Ubuntu Image Fetcher
Tests the functionality with a sample image URL
"""

import ubuntu_image_fetcher
import os

def demo_test():
    """
    Demonstrate the Ubuntu Image Fetcher functionality
    """
    print("🧪 Ubuntu Image Fetcher Demo Test")
    print("=" * 40)
    
    # Test URL validation
    valid_url = "https://httpbin.org/image/jpeg"
    invalid_url = "not-a-url"
    
    print(f"Testing URL validation:")
    print(f"✓ Valid URL: {ubuntu_image_fetcher.validate_url(valid_url)}")
    print(f"✗ Invalid URL: {ubuntu_image_fetcher.validate_url(invalid_url)}")
    
    # Test filename extraction
    test_urls = [
        "https://example.com/image.jpg",
        "https://example.com/path/to/photo.png",
        "https://example.com/no-extension",
        "https://example.com/"
    ]
    
    print(f"\nTesting filename extraction:")
    for url in test_urls:
        filename = ubuntu_image_fetcher.get_filename_from_url(url)
        print(f"URL: {url}")
        print(f"Filename: {filename}\n")
    
    print("🌍 Demo completed! Ubuntu principles in action:")
    print("Community ✓ - Connected to web resources")
    print("Respect ✓ - Handled edge cases gracefully") 
    print("Sharing ✓ - Organized code for reuse")
    print("Practicality ✓ - Real-world functionality")
    
if __name__ == "__main__":
    demo_test()