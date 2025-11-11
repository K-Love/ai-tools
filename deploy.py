#!/usr/bin/env python3
"""
Master Deployment Script
Automates the entire deployment process
"""

import subprocess
import sys

def main():
    print("🚀 Mobidea AI Tools Affiliate System - Master Deployment")
    print("=" * 60)

    print("\n📋 Deployment Options:")
    print("1. Deploy to GitHub Pages (Recommended)")
    print("2. Deploy to Hugging Face Spaces")
    print("3. Deploy to both")
    print("4. Setup Cloudflare Worker")
    print("5. Submit URLs for indexing")

    choice = input("\nSelect option (1-5): ")

    if choice == '1':
        subprocess.run([sys.executable, 'scripts/publish-github.py'])
    elif choice == '2':
        subprocess.run([sys.executable, 'scripts/publish-huggingface.py'])
    elif choice == '3':
        subprocess.run([sys.executable, 'scripts/publish-github.py'])
        subprocess.run([sys.executable, 'scripts/publish-huggingface.py'])
    elif choice == '4':
        print("\n☁️ Cloudflare Worker Setup:")
        print("1. Go to: https://dash.cloudflare.com/")
        print("2. Navigate to Workers & Pages")
        print("3. Create a new Worker")
        print("4. Copy contents from scripts/edge-redirector.js")
        print("5. Replace YOUR_MOBIDEA_SMARTLINK_HERE with your actual smartlink")
        print("6. Deploy and note your worker URL")
    elif choice == '5':
        subprocess.run([sys.executable, 'scripts/indexnow-submit.py'])
    else:
        print("Invalid option")

if __name__ == '__main__':
    main()
