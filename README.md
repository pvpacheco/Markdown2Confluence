
# Python Script for Creating Confluence Pages from Markdown Files
Takes .md files from a folder and uses their content to create pages in Confluence.

## Step 1: Install the Library
First, you need to install the atlassian-python-api library. You can do this using pip:

```console
pip install atlassian-python-api
```

## Step 2: Configure Authentication
To authenticate with the Confluence API, you need an API token. This is the most secure method of authentication. Follow these steps to generate one:

1. Go to your account at `id.atlassian.com/manage-profile/security/api-tokens`.
2. Click "Create API token".
3. Give the token a name (e.g., "Confluence Script").
4. Copy the generated token. Keep it in a secure location, as it won't be shown again.

## Step 3: Create the Files Folder
Create a folder in the same directory as your Python script, for example, named markdown_content. Place all your .md files inside it.

### Example folder structure:

```console
/your_project
|-- markdown2confluence.py
|-- /content
|   |-- page1.md
|   |-- page2.md
|   |-- page3.md
```

## Step 4: Configure the Script
Fill in the CONFLUENCE_URL, USERNAME, API_TOKEN, and SPACE_KEY variables at the beginning of the script with your own information.

## Step 5: Run the Script
Make sure the markdown_content folder is in the same directory as the script and contains your .md files.

Open your terminal in the script's folder and run the command:

```console
python confluence_script.py
```