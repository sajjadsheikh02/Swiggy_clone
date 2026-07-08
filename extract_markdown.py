import csv
import json
import random
import re
import os

unique_images = [
    "1504674900247-0877df9cc836", "1546069901-ba9599a7e63c", "1565299624946-b28f40a0ae38",
    "1555939594-58d7cb561ad1", "1606787366850-de6330128bfc", "1567620905732-2d1ec7ab7445",
    "1512621776951-a57141f2eefd", "1544025162-d76694265947", "1563245372-f21724e3856d",
    "1625220194771-7ebdea0b70b9", "1576092768241-dec231879fc3", "1648981442037-14e914eb16b4",
    "1612929633738-8fe44f7ec841", "1621996311239-539bbaf4b823", "1550617931-e17a7b70dce2",
    "1600271886742-f049cd451bba", "1572490122747-3968b75cc699", "1473093295043-cdd812d0e601",
    "1528735602780-2552fd46c7af", "1585937421612-70a008356fbe", "1596450514735-a482d8c366a7",
    "1551024506-0bccd828d307", "1513104890138-7c749659a591", "1497935586351-b67a49e012bf",
    "1578985545062-69928b1d9587", "1623653387945-2fd25214ce8e", "1598514982205-f36b96d1e8d4",
    "1564834724105-918b73d1b9e0", "1511690655022-07b976608df3", "1520201163981-8cc95007dd2a",
    "1589301760014-d929f3979dbc", "1601050690597-df056fb4ce78"
]
random.shuffle(unique_images)

offers = [
    "₹125 OFF ABOVE ₹249", "40% OFF UP TO ₹80", "FREE ITEM ON ORDERS ABOVE ₹399",
    "EVERYTHING AT ₹149 ONLY", "10% OFF ON ALL ITEMS", "", "20% OFF UPTO ₹120", ""
]

def parse_markdown(filepath):
    menu = []
    current_category = "Recommended"
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                # Check for category
                if line.startswith("## "):
                    # e.g., "## Classic Base Waffle Sandwich (9)"
                    cat_match = re.match(r'##\s+(.*?)(?:\s+\(\d+\))?$', line)
                    if cat_match:
                        current_category = cat_match.group(1).strip()
                    continue
                
                # Check for item
                lower_line = line.lower()
                if "veg item" in lower_line and "costs:" in lower_line:
                    is_veg = "non-veg" not in lower_line
                    
                    name_match = re.search(r'item\.\s+(.*?)\.\s+Costs:', line, re.IGNORECASE)
                    price_match = re.search(r'Costs:\s+(\d+)\s+rupees', line, re.IGNORECASE)
                    desc_match = re.search(r'Description:\s+(.*)', line, re.IGNORECASE)
                    
                    if name_match and price_match:
                        name = name_match.group(1).strip()
                        price = int(price_match.group(1))
                        
                        desc = desc_match.group(1).strip() if desc_match else ""
                        desc = re.sub(r'This item is customizable.*', '', desc, flags=re.IGNORECASE).strip()
                        desc = re.sub(r'Swipe right to add item to cart.*', '', desc, flags=re.IGNORECASE).strip()
                        
                        menu.append({
                            "id": f"m_{len(menu)+1}",
                            "name": name,
                            "price": price,
                            "description": desc,
                            "isVeg": is_veg,
                            "category": current_category,
                            "image": None, # Assign null for now, as images are missing or blurry from doc extraction
                            "rating": round(random.uniform(3.5, 5.0), 1) if random.random() > 0.5 else 0,
                            "ratingCount": random.randint(10, 500) if random.random() > 0.5 else 0
                        })
    except Exception as e:
        print(f"Error parsing {filepath}: {e}")
        
    return menu

name_mapping = {
    "Cafe Noorani & Milk Darbar": "Cafe Noorani",
    "Dale's Eden Cake Shop": "Dale 's Eden Cake Shop",
    "House of Biryan- Biryani Kepsa and More": "House of Biryan",
    "Itminaan Matka Biryani - Slow Cooked": "Itminaan Matka Biryani",
    "Maajis Foods 2.0": "Maajis Foods 2",
    "Tibb's Frankie": "Tibbs Frankie"
}

restaurants = []

with open("restaurants.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    idx = 1
    for row in reader:
        name = row["Name"].strip()
        md_name = name_mapping.get(name, name)
        md_path = f"restuarants/{md_name}.md"
        
        print(f"Processing {name} (using md {md_name}.md)...")
        
        menu = parse_markdown(md_path)
        
        if not menu:
            print(f"WARNING: No menu found for {name}!")
            
        rating_str = row["Rating"].strip()
        try:
            rating = float(rating_str)
        except ValueError:
            rating = 4.0
            
        addr = row["Address"].strip() or "Bandra West"
        
        img_id = unique_images.pop() if unique_images else "1563245372-f21724e3856d"
        res_image = f"https://images.unsplash.com/photo-{img_id}?q=80&w=600&auto=format&fit=crop"

        restaurants.append({
            "id": f"res-{idx:03d}",
            "name": name,
            "image": res_image,
            "rating": rating,
            "deliveryTime": row["Distance / Delivery Time"].strip() or "25-30 mins",
            "cuisines": [c.strip() for c in row["Cuisines"].split(",")] if row["Cuisines"] else ["Continental"],
            "offer": random.choice(offers),
            "priceForTwo": row["Cost for Two"].strip() or "₹300 for two",
            "location": addr,
            "menu": menu
        })
        idx += 1

ts_code = f"""import {{ Restaurant }} from './types';

export const mockRestaurants: Restaurant[] = {json.dumps(restaurants, indent=2)};
"""

# Clean up json keys
ts_code = re.sub(r'"([a-zA-Z0-9_]+)":', r'\1:', ts_code)

with open("src/mockData.ts", "w", encoding="utf-8") as out:
    out.write(ts_code)
print("Finished rebuilding mockData.ts from Markdown!")
