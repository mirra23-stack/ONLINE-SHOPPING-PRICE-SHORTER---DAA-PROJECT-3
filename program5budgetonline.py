makeup_dataset = [
    {"name": "Face Primer", "price": 450},
    {"name": "Sunscreen", "price": 550},
    {"name": "Concealer", "price": 350},
    {"name": "Setting Powder", "price": 400},
    {"name": "Blush", "price": 299},
    {"name": "Eyeshadow Palette", "price": 899},
    {"name": "Eyeliner", "price": 199},
    {"name": "Mascara", "price": 399},
    {"name": "Eyebrow Pencil", "price": 250},
    {"name": "Lipstick", "price": 499}
]

print("Original Products Listing:")
for product in makeup_dataset:
    print(f"- {product['name']}: Rs. {product['price']}")
    
print("-" * 40)

makeup_dataset.sort(key=lambda product: product["price"])

print("Sorted Result (Price: Low to High):")
for product in makeup_dataset:
    print(f"- {product['name']}: Rs. {product['price']}")