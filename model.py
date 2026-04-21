import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

print("Loading data...")

ratings = pd.read_csv("data/ratings.csv")
products = pd.read_csv("data/products.csv")

# Reduce size for speed (IMPORTANT)
ratings = ratings.head(10000)
products = products.head(3000)

# Merge
df = pd.merge(ratings, products, on="productId")

# Pivot table
user_product_matrix = df.pivot_table(
    index='userId',
    columns='product_name',
    values='rating'
)

user_product_matrix_filled = user_product_matrix.fillna(0)

# Similarity
similarity = cosine_similarity(user_product_matrix_filled.T)

similarity_df = pd.DataFrame(
    similarity,
    index=user_product_matrix.columns,
    columns=user_product_matrix.columns
)

print("Model ready ✅")

def recommend(product_name, top_n=5):
    if product_name not in similarity_df.columns:
        return ["Product not found"]

    scores = similarity_df[product_name].sort_values(ascending=False)
    return scores.iloc[1:top_n+1].index.tolist()