import os
from atlassian import Confluence
import getpass

# --- Configuration ---
# The URL of your Confluence instance (e.g., "https://mycompany.atlassian.net")
CONFLUENCE_URL = "YOUR_URL_HERE"
# Your Atlassian username (usually your email)
USERNAME = "YOUR_EMAIL_HERE"
# The API token you generated in Step 2
API_TOKEN = "YOUR_API_TOKEN_HERE"
# The "Space Key" where the pages will be created
# You can find the key in your space's URL (e.g., "https://YOUR_URL/wiki/spaces/SPACE_KEY/...")
SPACE_KEY = "YOUR_SPACE_KEY_HERE"
# The path to the folder containing the .md files
CONTENT_FOLDER = "content"


def create_confluence_page(title, content, space):
    """
    Creates a new page in Confluence.
    """
    confluence = Confluence(
        url=CONFLUENCE_URL,
        username=USERNAME,
        password=API_TOKEN
    )

    try:
        confluence.create_page(
            space=space,
            title=title,
            body=content,
            parent_id=None  # Set the parent page title if you want to create child pages
        )
        print(f"Page '{title}' created successfully!")
    except Exception as e:
        print(f"Error creating page '{title}': {e}")


def main():
    if not os.path.exists(CONTENT_FOLDER):
        print(f"The folder '{CONTENT_FOLDER}' was not found.")
        return

    md_files = [f for f in os.listdir(CONTENT_FOLDER) if f.endswith('.md')]

    if not md_files:
        print(f"No .md files found in the '{CONTENT_FOLDER}' folder.")
        return

    print(f"Starting page creation in space '{SPACE_KEY}'...")

    for file in md_files:
        full_path = os.path.join(CONTENT_FOLDER, file)
        
        # The page title will be the file name, without the .md extension
        page_title = os.path.splitext(file)[0].replace('_', ' ').title()
        
        with open(full_path, 'r', encoding='utf-8') as f:
            markdown_content = f.read()

        create_confluence_page(page_title, markdown_content, SPACE_KEY)

    print("\nProcess completed.")

if __name__ == "__main__":
    main()