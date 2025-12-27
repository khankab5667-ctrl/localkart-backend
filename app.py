from flask import Flask, request, jsonify
from models import get_db, create_tables
from utils import hash_password, verify_password

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "🔥 LocalKart Backend API Working!", "success": True})

# REGISTER
@app.route('/signup', methods=['POST'])
def signup():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    conn = get_db()
    cur = conn.cursor()

    try:
        cur.execute("INSERT INTO users (email, password) VALUES (?,?)",
                    (email, hash_password(password)))
        conn.commit()
        return jsonify({"success": True, "message": "Account created"})
    except:
        return jsonify({"success": False, "message": "Email already registered"})

# LOGIN
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE email=?", (email,))
    user = cur.fetchone()

    if user and verify_password(user["password"], password):
        return jsonify({"success": True, "user_id": user["id"]})
    return jsonify({"success": False, "message": "Invalid credentials"})

# ADD SHOP
@app.route('/add_shop', methods=['POST'])
def add_shop():
    data = request.json
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""INSERT INTO shops (user_id, name, area, category, description, phone)
                   VALUES (?,?,?,?,?,?)""",
                (data['user_id'], data['name'], data['area'], data['category'],
                 data['description'], data['phone']))
    conn.commit()
    return jsonify({"success": True, "message": "Shop Added"})

# ADD ITEM (Base64 image also supported)
@app.route('/add_item', methods=['POST'])
def add_item():
    data = request.json
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""INSERT INTO items (shop_id, name, price, category, description, image)
                   VALUES (?,?,?,?,?,?)""",
                (data['shop_id'], data['name'], data['price'], data['category'],
                 data['description'], data['image']))
    conn.commit()
    return jsonify({"success": True, "message": "Item Added"})

if __name__ == "__main__":
    create_tables()
    app.run(host="0.0.0.0", port=5000)
