import requests
import json
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    user_input = request.json["message"]


    response = requests.post("http://localhost:11434/api/generate", json={
        "model": "llama3.2",
        "prompt": user_input,
        "stream": False,  
    })
    data  = response.json()
    return jsonify({"response": data["response"]})


if __name__ == '__main__':
    app.run(debug=True)  
