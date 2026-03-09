from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from recommendation import generate_outfit

app = Flask(__name__)
CORS(app)

# Home page route
@app.route('/')
def home():
    return render_template("index.html")

# Recommendation API
@app.route('/recommend', methods=['POST'])
def recommend():

    data = request.json

    occasion = data['occasion']
    style = data['style']
    weather = data['weather']

    outfit = generate_outfit(occasion, style, weather)

    return jsonify({"outfit": outfit})


if __name__ == '__main__':
    app.run(debug=True)