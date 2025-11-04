from flask import Flask, request, jsonify

app = Flask(__name__)

# VULNERABILITY 1: No API authentication
@app.route('/api/users', methods=['GET'])
def get_users():
    users = [
        {"id": 1, "name": "Admin", "email": "admin@company.com", "ssn": "123-45-6789"},
        {"id": 2, "name": "User", "email": "user@company.com", "ssn": "987-65-4321"}
    ]
    return jsonify(users)

# VULNERABILITY 2: SQL Injection risk
@app.route('/api/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    # Simulated vulnerable query
    result = f"Searching for: {query}"
    return jsonify({"query": result})

# VULNERABILITY 3: No rate limiting
@app.route('/api/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    # Simulated login (insecure)
    if username == "admin" and password == "admin123":
        return jsonify({"token": "12345-hardcoded-token"})
    return jsonify({"error": "Invalid credentials"}), 401

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
