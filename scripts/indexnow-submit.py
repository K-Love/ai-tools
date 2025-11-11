#!/usr/bin/env python3
"""
IndexNow Fast Indexing Script
Submits all your pages to search engines instantly
"""

import requests
import json

# Your URLs to index
URLS = [
    # Add your deployed URLs here after publishing
    # Example: "https://yourusername.github.io/repo/chatgpt-alternative.html",
]

def submit_to_indexnow(urls):
    """Submit URLs to IndexNow for instant indexing"""

    # IndexNow endpoint (works for Bing, Yandex, etc.)
    endpoint = "https://api.indexnow.org/indexnow"

    # Generate a simple key (you can use any string)
    api_key = "your-unique-key-12345"

    payload = {
        "host": "yourdomain.com",  # Replace with your actual domain
        "key": api_key,
        "urlList": urls
    }

    try:
        response = requests.post(endpoint, json=payload)
        if response.status_code == 200:
            print(f"✓ Successfully submitted {len(urls)} URLs to IndexNow")
        else:
            print(f"⚠ IndexNow response: {response.status_code}")
    except Exception as e:
        print(f"✗ Error: {e}")

def submit_to_google(urls):
    """Submit URLs to Google for indexing"""
    print("\n📊 Google Indexing:")
    print("1. Go to: https://search.google.com/search-console")
    print("2. Add your property (website)")
    print("3. Use URL Inspection tool to submit each URL")
    print("4. Or submit sitemap.xml")

if __name__ == '__main__':
    if not URLS:
        print("⚠ Please add your deployed URLs to the URLS list first!")
    else:
        submit_to_indexnow(URLS)
        submit_to_google(URLS)
