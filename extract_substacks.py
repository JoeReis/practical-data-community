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

def parse_substack_info(comment_text: str) -> Dict[str, str]:
    """
    Parse Substack information from a comment.
    
    Returns:
        Dictionary with keys: title, handle, url, notes
    """
    urls = extract_substack_urls(comment_text)
    
    if not urls:
        return None
    
    # Extract handle from URL (username part)
    handle = urls[0] if urls else "TBD"
    url = f"https://{handle}.substack.com" if handle != "TBD" else "TBD"
    
    return {
        'title': 'TBD',  # Would need to fetch from Substack page
        'handle': f"@{handle}",
        'url': url,
        'notes': 'Extracted from comment, title needs manual verification'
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
    """
    print("LinkedIn Substack Extractor")
    print("=" * 50)
    print("\nThis script requires manual data collection from LinkedIn.")
    print("LinkedIn blocks automated scraping and requires authentication.")
    print("\nManual steps:")
    print("1. Login to LinkedIn")
    print("2. Navigate to the post URL")
    print("3. Copy comments containing Substack mentions")
    print("4. Add them to this script or a separate file")
    print("5. Run the parsing function")
    print("\nFor now, a template CSV has been created.")
    
    # Example usage with sample data (would be replaced with actual comments)
    sample_comments = [
        # Add actual comments here after manual collection
    ]
    
    if not sample_comments:
        print("\nNo comments to process. Please add comments to the script.")
        print("Template CSV created: substacks.csv")
    else:
        substacks = []
        for comment in sample_comments:
            info = parse_substack_info(comment)
            if info:
                substacks.append(info)
        
        if substacks:
            save_to_csv(substacks)
        else:
            print("No Substack URLs found in comments.")

if __name__ == "__main__":
    main()
