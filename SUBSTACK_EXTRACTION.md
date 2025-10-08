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

### linkedin_comments_template.txt
Template file showing the expected format for manual comment collection. Users can copy comments from LinkedIn and paste them into this file, then run the extraction script.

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
4. **Copy comments to template file**:
   - Use `linkedin_comments_template.txt` as a starting point
   - Paste one comment per line
   - Only include comments that mention Substacks
5. **Run the extraction script**:
   ```bash
   python3 extract_substacks.py --input linkedin_comments_template.txt
   ```
6. **Review the output** in `substacks.csv`:
   - Visit each Substack URL to verify and update the title
   - Check that handles are correct
   - Fill in any "TBD" entries
7. **Mark unclear entries** as "TBD" and include the comment text in Notes

## Alternative Approaches

If you have LinkedIn API access or authentication capabilities:

1. **Use the Python script with input file**:
   ```bash
   # Save comments to a text file (one comment per line)
   python3 extract_substacks.py --input linkedin_comments.txt
   
   # Optionally attempt to fetch titles from Substack URLs
   python3 extract_substacks.py --input linkedin_comments.txt --fetch-titles
   ```

2. **Edit the script directly**: Add comment text to the `sample_comments` array in `extract_substacks.py`

3. **Browser Extension**: Use a browser extension to export comments as JSON/text

4. **Manual Copy-Paste**: Copy all comments to a text file and run the script with --input flag

## Tools Used
- **Python 3**: For text parsing and CSV generation
- **Regular Expressions**: For extracting Substack URLs from text
- **CSV Module**: For structured data output
- **urllib**: For optional title fetching from Substack URLs

## Script Features
- Extracts Substack URLs using regex pattern matching
- Parses handles/usernames from URLs
- Can read comments from a text file (--input flag)
- Optional automatic title fetching from Substack pages (--fetch-titles flag)
- Outputs to CSV with proper formatting
- Handles errors gracefully with TBD markers

## Next Steps
1. Someone with LinkedIn access needs to manually collect the data
2. Update `substacks.csv` with actual Substack information
3. Ensure all entries have valid URLs and titles
4. Review any TBD entries and fill in missing information
