import csv
import re

print("Loading data.md...")

try:
    with open('data.md', 'r', encoding='utf-8') as file:
        # Read all lines, strip whitespace, and ignore completely empty lines
        lines = [line.strip() for line in file.readlines() if line.strip()]
except FileNotFoundError:
    print("Error: Could not find 'data.md'. Make sure it is in the same folder.")
    exit()

def clean_text(text):
    """Removes leftover Markdown/HTML tags like <u> and </u>."""
    # Remove HTML tags
    text = re.sub(r'<[^>]+>', '', text)
    # Remove markdown bold/italic markers if any exist
    text = text.replace('*', '').replace('_', '')
    return text.strip()

extracted_restaurants = []
print("Scanning markdown for restaurant patterns...")

# Loop through every line in the file
for i, line in enumerate(lines):
    # Our "Anchor": Look for the line containing the cost for two
    if 'for two' in line and '₹' in line:
        try:
            # Based on the markdown pattern, grab the surrounding lines
            name = clean_text(lines[i-3])
            rating = clean_text(lines[i-2])
            cuisine = clean_text(lines[i-1])
            cost = clean_text(line)
            location = clean_text(lines[i+1])
            distance = clean_text(lines[i+2])
            
            # Basic validation to ensure we didn't grab garbage data
            if "km" in distance or "m" in distance:
                extracted_restaurants.append({
                    'Name': name,
                    'Rating': rating,
                    'Cuisines': cuisine,
                    'Cost for Two': cost,
                    'Location': location,
                    'Distance': distance
                })
        except IndexError:
            # Skip if we hit the top or bottom of the file unexpectedly
            continue

if extracted_restaurants:
    # Deduplicate the list (Swiggy often lists promoted restaurants twice)
    unique_data = {v['Name']: v for v in extracted_restaurants}.values()
    
    csv_filename = 'swiggy_bandra_markdown_data.csv'
    headers = ['Name', 'Rating', 'Cuisines', 'Cost for Two', 'Location', 'Distance']
    
    with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers)
        writer.writeheader()
        writer.writerows(unique_data)
        
    print(f"Success! Extracted {len(unique_data)} unique restaurants from the Markdown file.")
    print(f"Data perfectly formatted and saved to {csv_filename}")
else:
    print("Could not find the restaurant pattern in the text. Check the anchor logic.")