import csv
import json
import random
import re
import os
import zipfile
import shutil

# Unsplash unique images for the restaurant itself (from earlier)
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

def extract_docx_text(filepath):
    try:
        from docx import Document
        doc = Document(filepath)
        return [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    except Exception as e:
        print(f"Error reading docx {filepath}: {e}")
        return []

def extract_docx_images(filepath, dest_dir, prefix):
    extracted_images = []
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir, exist_ok=True)
        
    try:
        with zipfile.ZipFile(filepath, 'r') as zip_ref:
            media_files = [n for n in zip_ref.namelist() if n.startswith('word/media/')]
            # Sort to keep them roughly sequential
            media_files.sort(key=lambda x: int(re.search(r'\d+', x).group()) if re.search(r'\d+', x) else 0)
            
            for i, media_path in enumerate(media_files):
                ext = media_path.split('.')[-1]
                new_name = f"{prefix}_{i+1}.{ext}"
                dest_path = os.path.join(dest_dir, new_name)
                with zip_ref.open(media_path) as source, open(dest_path, "wb") as target:
                    shutil.copyfileobj(source, target)
                extracted_images.append(f"/images/restaurants/{prefix}/{new_name}")
    except Exception as e:
        print(f"Error extracting images from {filepath}: {e}")
    
    return extracted_images

def parse_menu(lines, images):
    menu = []
    current_category = "Recommended"
    img_idx = 0
    
    for line in lines:
        # Check if line looks like a category e.g., "Recommended (15)" or just short text
        if re.match(r'^[A-Za-z\s&]+(\s\(\d+\))?$', line) and len(line) < 30 and "item." not in line and "rupees" not in line and "₹" not in line:
            current_category = re.sub(r'\s\(\d+\)$', '', line).strip()
            continue
            
        # Parse the main item line
        if line.startswith("Veg item.") or line.startswith("Non-veg item."):
            is_veg = line.startswith("Veg item.")
            
            # e.g., "Non-veg item. 1 KG Tangdi Chicken Matka Biryani + FREE Dessert. Costs: 399 rupees, Offer:..."
            name_match = re.search(r'item\.\s+(.*?)\.\s+Costs:', line)
            price_match = re.search(r'Costs:\s+(\d+)\s+rupees', line)
            desc_match = re.search(r'Description:\s+(.*)', line)
            
            if name_match and price_match:
                name = name_match.group(1).strip()
                price = int(price_match.group(1))
                
                desc = desc_match.group(1).strip() if desc_match else ""
                # Clean up description (remove "Swipe right to add item to cart.")
                desc = re.sub(r'This item is customizable.*', '', desc).strip()
                desc = re.sub(r'Swipe right to add item to cart.*', '', desc).strip()
                
                img = None
                # Let's skip the first few images which might be the logo or banner.
                # Actually, Zomato/Swiggy scraped word docs usually have the images interspersed. 
                # Since we extracted sequentially, we just assign the next image if we still have some.
                # However, many items don't have images. The best we can do with plain text is 
                # randomly assign or sequentially assign until we run out.
                # For a better approach, let's just sequentially assign to the first few items.
                if img_idx < len(images):
                    img = images[img_idx]
                    img_idx += 1
                
                menu.append({
                    "id": f"m_{len(menu)+1}",
                    "name": name,
                    "price": price,
                    "description": desc,
                    "isVeg": is_veg,
                    "category": current_category,
                    "image": img,
                    "rating": 0,
                    "ratingCount": 0
                })
    return menu

restaurants = []

name_mapping = {
    "Cafe Noorani & Milk Darbar": "Cafe Noorani",
    "Dale's Eden Cake Shop": "Dale 's Eden Cake Shop",
    "House of Biryan- Biryani Kepsa and More": "House of Biryan",
    "Itminaan Matka Biryani - Slow Cooked": "Itminaan Matka Biryani",
    "Maajis Foods 2.0": "Maajis Foods 2",
    "Tibb's Frankie": "Tibbs Frankie"
}

with open("restaurants.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    idx = 1
    for row in reader:
        name = row["Name"].strip()
        docx_name = name_mapping.get(name, name)
        print(f"Processing {name} (using docx {docx_name})...")
        
        docx_path = f"restuarants/{docx_name}.docx"
        lines = []
        images = []
        if os.path.exists(docx_path):
            lines = extract_docx_text(docx_path)
            res_img_dir = f"public/images/restaurants/res_{idx:03d}"
            images = extract_docx_images(docx_path, res_img_dir, f"res_{idx:03d}")
        else:
            print(f"WARNING: Docx not found for {name} ({docx_path})")
            
        menu = parse_menu(lines, images)
        
        # If menu is empty, fallback to basic mock menu
        if not menu:
            menu = [
                {
                    "id": f"m{idx}_1",
                    "name": f"Special {name} Dish",
                    "price": random.randint(150, 500),
                    "description": "Chef's special recommendation.",
                    "isVeg": random.choice([True, False]),
                    "category": "Recommended",
                    "image": None,
                    "rating": 4.5,
                    "ratingCount": 10
                }
            ]
            
        # Parse Ratings
        rating_str = row["Rating"].strip()
        try:
            rating = float(rating_str)
        except ValueError:
            rating = 4.0
            
        # Extract location if possible
        addr = row["Address"].strip()
        if not addr:
            addr = "Bandra West"
            
        img_id = unique_images.pop() if unique_images else "1601050690597-df056fb4ce78"
        
        # Determine the restaurant's main image. Use Unsplash as the extracted ones are blurry.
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
print("Finished rebuilding mockData.ts")
