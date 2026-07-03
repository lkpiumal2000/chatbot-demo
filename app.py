from flask import Flask, render_template, request, jsonify
import pickle
import json

app = Flask(__name__)

# Load trained model and vectorizer
model = pickle.load(open("chatbot_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Load intents
with open("intents.json", "r") as file:
    intents = json.load(file)


# Function to get chatbot response
def get_response(user_message):
    X = vectorizer.transform([user_message.lower()])
    predicted_tag = model.predict(X)[0]

    for intent in intents["intents"]:
        if intent["tag"] == predicted_tag:
            return intent["responses"][0]

    return "Sorry, I didn’t understand your question."

    predicted_tag = model.predict(X)[0]

    for intent in intents["intents"]:
        if intent["tag"] == predicted_tag:
            return intent["responses"][0]

    return "Sorry, I didn’t understand your question."


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Chat API
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]
    response = get_response(user_message)

    return jsonify({"response": response})


if __name__ == "__main__":
    app.run(debug=True)