from flask import Flask, render_template, request
from model import recommend

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/recommend', methods=['POST'])
def get_recommendations():
    product = request.form['product']
    results = recommend(product)
    return render_template("index.html", recommendations=results, product=product)

if __name__ == "__main__":
    print("Server running...")
    app.run(debug=True)