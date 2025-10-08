# Substack List Extraction

## Overview
This directory contains data extraction work for compiling a list of Substacks mentioned in a LinkedIn post.

## Source
LinkedIn post: [Joseph Reis - Substack Migration Discussion](https://www.linkedin.com/posts/josephreis_seems-like-everyone-on-linkedin-is-moving-activity-7376033441429061632-8O_K/)

## Files

### substacks.csv
The output CSV file containing Substack information with the following fields:
- **Substack Title**: Main title/name of the Substack
- **Substack Handle**: @handle or username
- **URL**: Full Substack URL
- **Notes**: Additional context or TBD markers for unclear entries

### extract_substacks.py
Python script designed to help extract and parse Substack information from LinkedIn comments.

## Process & Limitations

### Automated Scraping Challenges
- **LinkedIn Authentication Required**: LinkedIn requires users to be logged in to view post comments
- **Anti-Bot Protection**: LinkedIn blocks automated scraping attempts
- **Rate Limiting**: API access is restricted without proper credentials

### Current Status
Due to the limitations above, the automated extraction could not be completed. The repository contains:
1. A template CSV file (`substacks.csv`) with the required structure
2. A Python script (`extract_substacks.py`) with utility functions for parsing Substack URLs
3. Documentation of the manual process required

## Manual Data Collection Process

To complete this task, someone with LinkedIn access needs to:

1. **Login to LinkedIn** in their browser
2. **Navigate** to the post URL above
3. **Scroll through all comments** to ensure they're all loaded (LinkedIn lazy-loads comments)
4. **Identify Substack mentions** in top-level comments
   - Look for URLs like `https://username.substack.com`
   - Look for text mentions like "my Substack" with usernames
   - Skip replies unless they contain new Substack references
5. **For each Substack found**, collect:
   - The Substack title (visit the URL to get the actual title)
   - The handle/username (from the URL: `username.substack.com`)
   - The full URL
   - Any additional context from the comment
6. **Update substacks.csv** with the collected data
7. **Mark unclear entries** as "TBD" and include the comment text in Notes

## Alternative Approaches

If you have LinkedIn API access or authentication capabilities:

1. **Use the Python script** with Selenium/Playwright:
   ```python
   # Install: pip install selenium beautifulsoup4
   # Manually login, then run the scraping logic
   ```

2. **Browser Extension**: Use a browser extension to export comments as JSON/text

3. **Manual Copy-Paste**: Copy all comments to a text file and run the regex patterns from the script

## Tools Used
- **Python 3**: For text parsing and CSV generation
- **Regular Expressions**: For extracting Substack URLs from text
- **CSV Module**: For structured data output

## Next Steps
1. Someone with LinkedIn access needs to manually collect the data
2. Update `substacks.csv` with actual Substack information
3. Ensure all entries have valid URLs and titles
4. Review any TBD entries and fill in missing information
