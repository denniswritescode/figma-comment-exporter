import requests
import os
from datetime import datetime
import urllib3
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Suppress only the specific warning
urllib3.disable_warnings(urllib3.exceptions.NotOpenSSLWarning) 

# --- CONFIGURATION ---
# Get required environment variables from .env file
FIGMA_TOKEN = os.environ.get('FIGMA_TOKEN')
FILE_KEY = os.environ.get('FILE_KEY')

# Validate that required environment variables are set
if not FIGMA_TOKEN:
    raise ValueError("FIGMA_TOKEN environment variable is required. Please check your .env file.")
if not FILE_KEY:
    raise ValueError("FILE_KEY environment variable is required. Please check your .env file.")
# ---------------------


def get_figma_comments():
    """
    Fetches all comments from a specific Figma file and prints them.
    """
    api_url = f'https://api.figma.com/v1/files/{FILE_KEY}/comments'
    headers = {'X-Figma-Token': FIGMA_TOKEN}

    try:
        response = requests.get(api_url, headers=headers)
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status() 

        data = response.json()
        comments = data.get('comments', [])

        if not comments:
            print("No comments found in this file.")
            return

        print(f"✅ Successfully fetched {len(comments)} comments. \n")

        # --- Print Each Comment in a Clean Format ---
        for comment in sorted(comments, key=lambda c: c['created_at']):
            user = comment['user']['handle']
            message = comment['message']
            
            # Format the timestamp into a readable date
            created_at_str = comment['created_at'].replace('Z', '+00:00')
            created_at_dt = datetime.fromisoformat(created_at_str)
            formatted_date = created_at_dt.strftime('%B %d, %Y at %I:%M %p')

            # Determine the status of the comment
            status = "Resolved" if comment.get('resolved_at') else "Open"

            print("---")
            print(f"Author: {user}")
            print(f"Date:   {formatted_date}")
            print(f"Status: {status}")
            print(f"Comment: {message}\n")

    except requests.exceptions.RequestException as e:
        print(f"🛑 Error making API request: {e}")
    except KeyError:
        print("🛑 Error: Unexpected data structure in API response. Check file key and token.")


if __name__ == "__main__":
    get_figma_comments()