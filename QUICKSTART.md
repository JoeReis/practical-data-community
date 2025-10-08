# Quick Start Guide: Extracting Substacks from LinkedIn

This guide shows you how to use the tools in this repository to extract Substack information from the LinkedIn post comments.

## What You'll Need
- Access to LinkedIn (logged in)
- Python 3 installed on your computer
- 10-15 minutes of time

## Step-by-Step Instructions

### Step 1: Collect Comments from LinkedIn

1. Open your browser and log in to LinkedIn
2. Visit the post: https://www.linkedin.com/posts/josephreis_seems-like-everyone-on-linkedin-is-moving-activity-7376033441429061632-8O_K/
3. Scroll through the comments to load them all (LinkedIn loads comments as you scroll)
4. For each comment that mentions a Substack:
   - Copy the entire comment text
   - Look for URLs like `https://username.substack.com`
   - Focus on top-level comments (not replies, unless they have new Substacks)

### Step 2: Prepare Your Input File

1. Open the file `linkedin_comments_template.txt` in a text editor
2. Delete the example comments
3. Paste each comment on a new line
4. Save the file (you can rename it to `linkedin_comments.txt` if you prefer)

**Example:**
```
Check out my data newsletter at https://joereis.substack.com where I share weekly insights!
I've been writing at https://data-insights.substack.com about analytics and ML
My Substack: https://awesome-data.substack.com - focused on data engineering
```

### Step 3: Run the Extraction Script

Open a terminal/command prompt and run:

```bash
# Basic extraction (titles will be marked as TBD)
python3 extract_substacks.py --input linkedin_comments_template.txt

# With automatic title fetching (requires internet access)
python3 extract_substacks.py --input linkedin_comments_template.txt --fetch-titles
```

### Step 4: Review and Clean Up the Output

1. Open `substacks.csv` in Excel, Google Sheets, or a text editor
2. For each entry:
   - Visit the Substack URL to get the official title
   - Update any "TBD" entries with the actual information
   - Verify the handle is correct
   - Add any relevant notes

3. Format should be:
   ```
   Substack Title,Substack Handle,URL,Notes
   "The Data Engineering Newsletter","@joereis","https://joereis.substack.com","Weekly insights on data engineering"
   ```

## Output Format

The CSV will have these columns:
- **Substack Title**: Official name of the Substack (e.g., "The Data Engineering Weekly")
- **Substack Handle**: Username/handle (e.g., "@joereis")
- **URL**: Full Substack URL (e.g., "https://joereis.substack.com")
- **Notes**: Additional context or "TBD" markers

## Troubleshooting

### "No Substack URLs found"
- Check that your comments actually contain URLs with "substack.com"
- Make sure each comment is on its own line
- Verify the file is saved in the correct format (plain text, UTF-8)

### Title fetching fails
- This is normal if Substack blocks automated requests
- Simply manually visit each URL and copy the title
- Add it to the CSV in the "Substack Title" column

### Script won't run
- Make sure Python 3 is installed: `python3 --version`
- Make sure you're in the correct directory
- Check that the script has the right permissions

## What the Script Does

1. **Reads comments** from your input file
2. **Extracts Substack URLs** using pattern matching
3. **Parses usernames** from the URLs (e.g., "joereis" from "joereis.substack.com")
4. **Optionally fetches titles** by visiting each Substack URL
5. **Generates CSV** with all the information formatted correctly

## Tips for Best Results

- ✅ Include the full comment text, not just the URL
- ✅ One comment per line
- ✅ Include context around the Substack mention
- ✅ Double-check URLs are correct before running the script
- ❌ Don't include reply threads unless they mention new Substacks
- ❌ Don't include the same Substack multiple times

## Need Help?

If you encounter issues:
1. Check the `SUBSTACK_EXTRACTION.md` for detailed documentation
2. Review the example in `linkedin_comments_template.txt`
3. Open an issue in the repository with your error message

---

**Remember**: This tool is designed to help you extract and organize data, but manual review is always needed to ensure accuracy and completeness!
