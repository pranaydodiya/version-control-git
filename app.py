from flask import Flask, jsonify, request, render_template
import json
from pymongo import MongoClient
import os

app = Flask(__name__)

MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017')
client = MongoClient(MONGO_URI)
db = client['todo_db']
collection = db['items']

@app.route('/api')
def api_data():
    with open('data.json') as f:
        data = json.load(f)
    return jsonify(data)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/todo')
def todo():
    return render_template('todo.html')

@app.route('/submittodoitem', methods=['POST'])
def submit_todo_item():
    data = request.get_json(force=True)
    if not data or 'itemName' not in data:
        return jsonify({'status': 'error', 'message': 'itemName required'}), 400
    result = collection.insert_one({
        'itemName': data.get('itemName'),
        'itemDescription': data.get('itemDescription')
    })
    return jsonify({'status': 'success', 'inserted_id': str(result.inserted_id)})

if __name__ == '__main__':
    app.run(debug=True)
