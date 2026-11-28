from flask import Flask, jsonify

app = Flask(__name__)

# Fake database - Pretends to be 3 different systems
DB = {
    "ID1001": "VALID",
    "ID1002": "VALID",
    "ID1003": "VALID",
    "ID1004": "INVALID",
    "ID1005": "VALID",
    "ID1006": "INVALID",
    "ID1007": "VALID",
    "ID1008": "VALID",
    "ID1009": "INVALID",
    "ID1010": "VALID",
}

@app.route('/validate/<record_id>')
def validate(record_id):
    status = DB.get(record_id, "NOT_FOUND")
    return jsonify({"record_id": record_id, "status": status})

@app.route('/')
def home():
    return "Mock API is running!"

if __name__ == '__main__':
    app.run(port=5000)