import csv
import json
import random

images = [
    "https://images.unsplash.com/photo-1504674900247-0877df9cc836?q=80&w=600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?q=80&w=600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?q=80&w=600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1555939594-58d7cb561ad1?q=80&w=600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1606787366850-de6330128bfc?q=80&w=600&auto=format&fit=crop",
    "https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?q=80&w=600&auto=format&fit=crop"
]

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
    idx = 6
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
        
        restaurants.append({
            "id": f"res-{idx:03d}",
            "name": row["Name"].strip(),
            "image": random.choice(images),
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

original = """import { Restaurant } from './types';

export const mockRestaurants: Restaurant[] = [
  {
    id: "res-001",
    name: "Meghana Foods",
    image: "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?q=80&w=600&auto=format&fit=crop",
    rating: 4.5,
    deliveryTime: "25-30 mins",
    cuisines: ["Biryani", "Andhra", "South Indian"],
    offer: "₹125 OFF ABOVE ₹249",
    priceForTwo: "₹400 for two",
    menu: [
      { id: "m1", name: "Chicken Biryani", price: 350, description: "Aromatic rice layered with marinated chicken.", isVeg: false },
      { id: "m2", name: "Paneer 65", price: 280, description: "Spicy and crispy fried paneer cubes.", isVeg: true }
    ]
  },
  {
    id: "res-002",
    name: "Truffles",
    image: "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?q=80&w=600&auto=format&fit=crop",
    rating: 4.4,
    deliveryTime: "30-35 mins",
    cuisines: ["Burgers", "American", "Desserts"],
    offer: "40% OFF UP TO ₹80",
    priceForTwo: "₹350 for two",
    menu: [
      { id: "m3", name: "All American Cheese Burger", price: 220, description: "Classic beef patty with cheddar.", isVeg: false },
      { id: "m4", name: "Ferrero Rocher Shake", price: 180, description: "Thick chocolate hazelnut milkshake.", isVeg: true }
    ]
  },
  {
    id: "res-003",
    name: "Haldiram's",
    image: "https://images.unsplash.com/photo-1601050690597-df056fb4ce78?q=80&w=600&auto=format&fit=crop",
    rating: 4.2,
    deliveryTime: "20-25 mins",
    cuisines: ["North Indian", "Street Food", "Chaats"],
    offer: "FREE ITEM ON ORDERS ABOVE ₹399",
    priceForTwo: "₹250 for two",
    menu: [
      { id: "m5", name: "Chole Bhature", price: 160, description: "Spicy chickpea curry with fluffy fried bread.", isVeg: true },
      { id: "m6", name: "Raj Kachori", price: 120, description: "Crispy shell stuffed with yogurt and chutneys.", isVeg: true }
    ]
  },
  {
    id: "res-004",
    name: "Imperial Restaurant",
    image: "https://images.unsplash.com/photo-1626777552726-4a6b54c97e46?q=80&w=600&auto=format&fit=crop",
    rating: 4.1,
    deliveryTime: "35-40 mins",
    cuisines: ["Mughlai", "Chinese"],
    offer: "EVERYTHING AT ₹149 ONLY",
    priceForTwo: "₹500 for two",
    menu: [
      { id: "m7", name: "Mutton Rogan Josh", price: 420, description: "Tender mutton cooked in Kashmiri spices.", isVeg: false },
      { id: "m8", name: "Garlic Naan", price: 60, description: "Butter flatbread with crushed garlic.", isVeg: true }
    ]
  },
  {
    id: "res-005",
    name: "Ananda Bhavan",
    image: "https://images.unsplash.com/photo-1589301760014-d929f3979dbc?q=80&w=600&auto=format&fit=crop",
    rating: 4.6,
    deliveryTime: "15-20 mins",
    cuisines: ["South Indian", "Pure Veg"],
    offer: "10% OFF ON ALL ITEMS",
    priceForTwo: "₹200 for two",
    menu: [
      { id: "m9", name: "Masala Dosa", price: 90, description: "Crispy crepe filled with potato masala.", isVeg: true },
      { id: "m10", name: "Filter Coffee", price: 40, description: "Authentic South Indian chicory blend coffee.", isVeg: true }
    ]
  }
"""

new_res_str = json.dumps(restaurants, indent=2)

new_res_str = new_res_str[1:]

with open("src/mockData.ts", "w", encoding="utf-8") as out:
    out.write(original)
    out.write(",\n")
    out.write(new_res_str)
    out.write(";")
