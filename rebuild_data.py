import csv
import json
import random

unique_images = [
    "1504674900247-0877df9cc836",
    "1546069901-ba9599a7e63c",
    "1565299624946-b28f40a0ae38",
    "1555939594-58d7cb561ad1",
    "1606787366850-de6330128bfc",
    "1567620905732-2d1ec7ab7445",
    "1512621776951-a57141f2eefd",
    "1544025162-d76694265947",
    "1563245372-f21724e3856d",
    "1625220194771-7ebdea0b70b9",
    "1576092768241-dec231879fc3",
    "1648981442037-14e914eb16b4",
    "1612929633738-8fe44f7ec841",
    "1621996311239-539bbaf4b823",
    "1550617931-e17a7b70dce2",
    "1600271886742-f049cd451bba",
    "1572490122747-3968b75cc699",
    "1473093295043-cdd812d0e601",
    "1528735602780-2552fd46c7af",
    "1585937421612-70a008356fbe",
    "1596450514735-a482d8c366a7",
    "1551024506-0bccd828d307",
    "1513104890138-7c749659a591",
    "1497935586351-b67a49e012bf",
    "1578985545062-69928b1d9587",
    "1623653387945-2fd25214ce8e",
    "1598514982205-f36b96d1e8d4",
    "1564834724105-918b73d1b9e0",
    "1511690655022-07b976608df3",
    "1520201163981-8cc95007dd2a",
    "1589301760014-d929f3979dbc",
    "1601050690597-df056fb4ce78"
]

random.shuffle(unique_images)

offers = [
    "₹125 OFF ABOVE ₹249",
    "40% OFF UP TO ₹80",
    "FREE ITEM ON ORDERS ABOVE ₹399",
    "EVERYTHING AT ₹149 ONLY",
    "10% OFF ON ALL ITEMS",
    "",
    "20% OFF UPTO ₹120",
    ""
]

restaurants = []

with open("swiggy_bandra_markdown_data.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    idx = 1
    for row in reader:
        dist_str = row["Distance"].replace("km", "").strip()
        try:
            dist = float(dist_str)
        except:
            dist = 2.0
            
        time_min = max(15, int(dist * 5))
        time_max = time_min + 5
        del_time = f"{time_min}-{time_max} mins"
        
        cuisines = [c.strip() for c in row["Cuisines"].replace("•", ",").split(",")]
        
        img_id = unique_images.pop()
        
        restaurants.append({
            "id": f"res-{idx:03d}",
            "name": row["Name"].strip(),
            "image": f"https://images.unsplash.com/photo-{img_id}?q=80&w=600&auto=format&fit=crop",
            "rating": float(row["Rating"]) if row["Rating"] else 4.0,
            "deliveryTime": del_time,
            "cuisines": cuisines,
            "offer": random.choice(offers),
            "priceForTwo": row["Cost for Two"],
            "menu": [
                {
                    "id": f"m{idx}_1",
                    "name": f"Special {cuisines[0] if cuisines else 'Dish'}",
                    "price": random.randint(150, 500),
                    "description": "Chef's special recommendation.",
                    "isVeg": random.choice([True, False])
                },
                {
                    "id": f"m{idx}_2",
                    "name": "House Dessert",
                    "price": random.randint(100, 250),
                    "description": "Sweet delight to end your meal.",
                    "isVeg": True
                }
            ]
        })
        idx += 1

ts_code = f"""import {{ Restaurant }} from './types';

export const mockRestaurants: Restaurant[] = {json.dumps(restaurants, indent=2)};
"""

# Convert JSON keys to TS syntax for cleanliness (optional, but let's do it)
import re
ts_code = re.sub(r'"(\w+)":', r'\1:', ts_code)

with open("src/mockData.ts", "w", encoding="utf-8") as out:
    out.write(ts_code)
