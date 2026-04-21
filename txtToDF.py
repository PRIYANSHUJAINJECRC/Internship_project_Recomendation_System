import pandas as pd

products = []
ratings = []
current_product = {}

print("Script started...")

with open("data/amazon-meta.txt", encoding="latin-1") as f:
    for i, line in enumerate(f):
        line = line.strip()

        # LIMIT for testing
        if i > 50000:
            break

        if line.startswith("ASIN:"):
            current_product["productId"] = line.split("ASIN:")[1].strip()
            print("Reading product:", current_product["productId"])

        elif line.startswith("title:"):
            current_product["product_name"] = line.split("title:")[1].strip()

        elif ("customer:" in line or "cutomer:" in line) and "rating:" in line:
            try:
                parts = line.split()
                user = None
                rating = None

                for j in range(len(parts)):
                    if "customer:" in parts[j] or "cutomer:" in parts[j]:
                        user = parts[j+1]
                    if "rating:" in parts[j]:
                        rating = float(parts[j+1])

                if user and rating:
                    ratings.append({
                        "userId": user,
                        "productId": current_product.get("productId"),
                        "rating": rating
                    })
            except:
                pass

        elif line == "":
            if "productId" in current_product and "product_name" in current_product:
                products.append(current_product)
            current_product = {}

print("Products collected:", len(products))
print("Ratings collected:", len(ratings))

# Save
pd.DataFrame(products).to_csv("data/products.csv", index=False)
pd.DataFrame(ratings).to_csv("data/ratings.csv", index=False)

print("CSV files created ✅")