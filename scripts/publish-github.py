#!/usr/bin/env python3
"""
GitHub Pages Publisher
Publishes all landing pages to GitHub Pages for free hosting
"""

import os
import subprocess
import sys

def publish_to_github():
    print("📦 Publishing to GitHub Pages...")

    # Initialize git repo if not exists
    if not os.path.exists('.git'):
        subprocess.run(['git', 'init'])
        subprocess.run(['git', 'checkout', '-b', 'main'])

    # Copy pages to root
    subprocess.run(['cp', '-r', 'pages/*', '.'])

    # Create index.html (directory listing)
    with open('index.html', 'w') as f:
        f.write("""<!DOCTYPE html>
<html><head><title>AI Tools Directory</title></head>
<body><h1>AI Tools - Click any link below</h1><ul>""")

        for file in os.listdir('pages'):
            if file.endswith('.html'):
                f.write(f'<li><a href="{file}">{file}</a></li>')

        f.write("</ul></body></html>")

    # Git commands
    subprocess.run(['git', 'add', '.'])
    subprocess.run(['git', 'commit', '-m', 'Deploy AI tools pages'])

    print("✓ Ready to push!")
    print("\nNext steps:")
    print("1. Create a new GitHub repository")
    print("2. Run: git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git")
    print("3. Run: git push -u origin main")
    print("4. Enable GitHub Pages in repo settings (Settings > Pages > Source: main branch)")
    print("5. Your pages will be live at: https://YOUR-USERNAME.github.io/YOUR-REPO/")

if __name__ == '__main__':
    publish_to_github()
