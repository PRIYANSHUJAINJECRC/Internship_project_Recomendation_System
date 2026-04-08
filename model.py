import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# ✅ Load dataset
def load_data():
    df = pd.read_csv("data/interactions.csv")
    return df

# ✅ Create user-item matrix
def create_matrix(df):
    matrix = df.pivot_table(index='user_id', columns='item_id', values='rating').fillna(0)
    return matrix

# ✅ Compute similarity
def compute_similarity(matrix):
    similarity = cosine_similarity(matrix)
    return similarity

# ✅ Recommendation logic
def recommend(user_id, matrix, similarity, top_n=3):
    user_index = list(matrix.index).index(user_id)

    similar_users = list(enumerate(similarity[user_index]))
    similar_users = sorted(similar_users, key=lambda x: x[1], reverse=True)

    recommendations = {}

    for i, score in similar_users[1:]:
        for item, rating in matrix.iloc[i].items():
            if matrix.iloc[user_index][item] == 0 and rating > 0:
                recommendations[item] = recommendations.get(item, 0) + score

    recommended_items = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)

    return [item for item, _ in recommended_items[:top_n]]