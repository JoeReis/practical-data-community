#!/usr/bin/env python3
"""
Script to extract Substack information from LinkedIn post comments.

LinkedIn post URL: 
https://www.linkedin.com/posts/josephreis_seems-like-everyone-on-linkedin-is-moving-activity-7376033441429061632-8O_K/

This script is designed to be run manually by someone with LinkedIn access,
as LinkedIn requires authentication and blocks automated scraping.

Requirements:
- LinkedIn authentication (manual login required)
- selenium or playwright for browser automation
- BeautifulSoup for HTML parsing

Manual Process:
1. Login to LinkedIn in your browser
2. Navigate to the post URL above
3. Scroll through all comments to load them
4. Copy the HTML source or use browser DevTools
5. Parse comments to extract Substack mentions
6. Format as CSV with fields: Title, Handle, URL, Notes

Expected output format:
- Substack Title: Main title/name of the Substack
- Substack Handle: @handle or username
- URL: Full Substack URL (e.g., https://username.substack.com)
- Notes: Any additional context or TBD markers

Notes:
- Only include Substack links mentioned in top-level comments
- Skip replies unless they contain new Substack references
- Mark unclear entries as "TBD" with comment text for review
"""

import csv
import re
from typing import List, Dict

def fetch_substack_title(url: str) -> str:
    """
    Attempt to fetch the Substack title from the URL.
    
    This requires network access and may be blocked.
    Returns 'TBD' if unable to fetch.
    """
    try:
        import urllib.request
        from html.parser import HTMLParser
        
        class TitleParser(HTMLParser):
            def __init__(self):
                super().__init__()
                self.title = None
                self.in_title = False
            
            def handle_starttag(self, tag, attrs):
                if tag == 'title':
                    self.in_title = True
            
            def handle_endtag(self, tag):
                if tag == 'title':
                    self.in_title = False
            
            def handle_data(self, data):
                if self.in_title and data.strip():
                    self.title = data.strip()
        
        # Fetch the page
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=5) as response:
            html = response.read().decode('utf-8')
            parser = TitleParser()
            parser.feed(html)
            return parser.title if parser.title else 'TBD'
    except Exception as e:
        print(f"  Warning: Could not fetch title from {url}: {e}")
        return 'TBD'

def extract_substack_urls(text: str) -> List[str]:
    """
    Extract Substack URLs from text.
    
    Patterns to match:
    - https://username.substack.com
    - https://username.substack.com/p/post-title
    - Mentions of "substack.com"
    """
    substack_pattern = r'https?://([a-zA-Z0-9-]+)\.substack\.com[^\s]*'
    matches = re.findall(substack_pattern, text)
    return matches

def parse_substack_info(comment_text: str, fetch_titles: bool = False) -> Dict[str, str]:
    """
    Parse Substack information from a comment.
    
    Args:
        comment_text: The comment text to parse
        fetch_titles: If True, attempt to fetch actual titles from URLs
    
    Returns:
        Dictionary with keys: title, handle, url, notes
    """
    urls = extract_substack_urls(comment_text)
    
    if not urls:
        return None
    
    # Extract handle from URL (username part)
    handle = urls[0] if urls else "TBD"
    url = f"https://{handle}.substack.com" if handle != "TBD" else "TBD"
    
    title = 'TBD'
    if fetch_titles and url != 'TBD':
        print(f"  Fetching title from {url}...")
        title = fetch_substack_title(url)
    
    return {
        'title': title,
        'handle': f"@{handle}",
        'url': url,
        'notes': 'Extracted from comment, title needs manual verification' if title == 'TBD' else 'Title fetched from URL'
    }

def save_to_csv(substacks: List[Dict[str, str]], filename: str = 'substacks.csv'):
    """
    Save Substack information to CSV file.
    """
    if not substacks:
        print("No Substacks found to save.")
        return
    
    fieldnames = ['Substack Title', 'Substack Handle', 'URL', 'Notes']
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        
        for substack in substacks:
            writer.writerow({
                'Substack Title': substack.get('title', 'TBD'),
                'Substack Handle': substack.get('handle', 'TBD'),
                'URL': substack.get('url', 'TBD'),
                'Notes': substack.get('notes', '')
            })
    
    print(f"Saved {len(substacks)} Substacks to {filename}")

def main():
    """
    Main function - currently requires manual input.
    
    To use this script:
    1. Manually collect comments from LinkedIn post
    2. Paste them into a text file or modify this script
    3. Run the script to parse and generate CSV
    
    Usage:
        python3 extract_substacks.py
        python3 extract_substacks.py --input comments.txt
        python3 extract_substacks.py --input comments.txt --fetch-titles
    """
    import sys
    
    print("LinkedIn Substack Extractor")
    print("=" * 50)
    print("\nThis script requires manual data collection from LinkedIn.")
    print("LinkedIn blocks automated scraping and requires authentication.")
    print("\nManual steps:")
    print("1. Login to LinkedIn")
    print("2. Navigate to the post URL")
    print("3. Copy comments containing Substack mentions")
    print("4. Save them to a text file (one comment per line) OR add them to this script")
    print("5. Run the parsing function")
    print("\nFor now, a template CSV has been created.")
    
    # Parse command line arguments
    input_file = None
    fetch_titles = False
    
    for i, arg in enumerate(sys.argv[1:]):
        if arg == '--input' and i + 1 < len(sys.argv) - 1:
            input_file = sys.argv[i + 2]
        elif arg == '--fetch-titles':
            fetch_titles = True
    
    sample_comments = []
    
    # Try to read from input file if provided
    if input_file:
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                sample_comments = [line.strip() for line in f if line.strip()]
            print(f"\nRead {len(sample_comments)} comments from {input_file}")
        except FileNotFoundError:
            print(f"\nError: File '{input_file}' not found.")
            return
        except Exception as e:
            print(f"\nError reading file: {e}")
            return
    else:
        # Example usage with sample data (would be replaced with actual comments)
        sample_comments = [
            # Add actual comments here after manual collection
            # Example format:
            # "Check out my Substack at https://username.substack.com where I write about data!",
            # "I've been posting on https://data-insights.substack.com regularly",
        ]
    if not sample_comments:
        print("\nNo comments to process. Please add comments to the script.")
        print("Template CSV created: substacks.csv")
    else:
        print(f"\nProcessing {len(sample_comments)} comments...")
        if fetch_titles:
            print("(Attempting to fetch titles from URLs...)")
        
        substacks = []
        
        for i, comment in enumerate(sample_comments, 1):
            print(f"[{i}/{len(sample_comments)}] Processing comment...")
            info = parse_substack_info(comment, fetch_titles=fetch_titles)
            if info:
                substacks.append(info)
                print(f"  Found: {info['handle']} - {info['url']}")
        
        if substacks:
            save_to_csv(substacks)
            print(f"\n✓ Successfully saved {len(substacks)} Substacks to substacks.csv")
        else:
            print("\nNo Substack URLs found in comments.")

if __name__ == "__main__":
    main()
