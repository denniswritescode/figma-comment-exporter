# Figma Comment Exporter

A Python script to export comments from Figma files using the Figma API.

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Create a `.env` file in the project root:**
   ```
   FIGMA_TOKEN=your_figma_personal_access_token
   FILE_KEY=your_figma_file_key
   ```

   - Get your Figma Personal Access Token from: https://www.figma.com/developers/api#access-tokens
   - Find your file key in the Figma URL: `https://figma.com/file/FILE_KEY/File-Name`

3. **Run the script:**
   ```bash
   python get_comments.py
   ```

## Security

- The `.env` file is excluded from version control via `.gitignore`
- Never commit your actual API tokens to the repository
- Each developer should have their own `.env` file with their personal tokens

## Requirements

- Python 3.6+
- `requests` library
- `python-dotenv` library
