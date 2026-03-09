import random

outfits = {
    "casual_summer": ["T-shirt + Jeans", "Shirt + Shorts"],
    "formal_winter": ["Blazer + Shirt + Trousers"],
    "party": ["Black Dress + Heels", "Jacket + Denim"]
}

def generate_outfit(occasion, style, weather):

    if style == "Casual" and weather == "Summer":
        return random.choice(outfits["casual_summer"])

    elif style == "Formal" and weather == "Winter":
        return random.choice(outfits["formal_winter"])

    elif occasion == "Party":
        return random.choice(outfits["party"])

    else:
        return "Shirt + Jeans + Sneakers"