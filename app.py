from flask import Flask, request, jsonify, render_template
from model import load_data, create_matrix, compute_similarity, recommend

app = Flask(__name__)

print("Starting Recommendation System...")

# Load data
df = load_data()
matrix = create_matrix(df)
similarity = compute_similarity(matrix)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def get_recommendations():
    user_id = int(request.form["user_id"])

    if user_id not in matrix.index:
        return jsonify({"error": "User not found"})

    recs = recommend(user_id, matrix, similarity)

    return jsonify({"recommendations": recs})

if __name__ == "__main__":
    app.run(debug=True)