#!/usr/bin/env python3
"""
Hugging Face Spaces Publisher
Publishes landing pages to Hugging Face Spaces (free hosting)
"""

import os
import shutil

def publish_to_huggingface():
    print("🤗 Preparing for Hugging Face Spaces...")

    # Create app.py for Gradio interface
    with open('app.py', 'w') as f:
        f.write("""import gradio as gr
import os

def create_interface():
    pages = {}
    for file in os.listdir('pages'):
        if file.endswith('.html'):
            with open(f'pages/{file}', 'r') as f:
                pages[file] = f.read()

    return gr.HTML(list(pages.values())[0])

demo = gr.Interface(fn=create_interface, inputs=None, outputs="html")
demo.launch()
""")

    # Create requirements.txt
    with open('requirements.txt', 'w') as f:
        f.write("gradio\n")

    print("✓ Hugging Face files created!")
    print("\nNext steps:")
    print("1. Create account at huggingface.co")
    print("2. Create new Space (Gradio SDK)")
    print("3. Upload all files including pages/ folder")
    print("4. Your pages will be live at: https://huggingface.co/spaces/YOUR-USERNAME/YOUR-SPACE")

if __name__ == '__main__':
    publish_to_huggingface()
