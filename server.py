# app.py - VAYU 1.0 SERVER - By NEXL C-CORP
from flask import Flask, request, jsonify
import secrets, os, json
from datetime import datetime, timedelta

app = Flask(__name__)

KEYS = {}
def save_keys():
    with open("keys.json", "w") as f:
        json.dump(KEYS, f)

def load_keys():
    global KEYS
    try:
        with open("keys.json", "r") as f:
            KEYS = json.load(f)
    except:
        KEYS = {}

load_keys()

# 1. MAKE KEY - Only NEXL C-CORP
@app.route('/make_key', methods=['POST'])
def make_key():
    data = request.json or {}
    slot = data.get("slot", "AEGIS").upper()
    import random
    chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    
    # Make 4 groups
    groups = []
    for i in range(4):
        g = ''.join(secrets.choice(chars) for _ in range(5))
        groups.append(g)
    
    # If it's a NORMAL key, put AEGIS at a random position
    if slot == "AEGIS":
        pos = random.randint(0, 3)
        groups[pos] = "AEGIS"
        key = "-".join(groups)
    else:
        # For FOUNDER or other slots, keep old style
        key = f"{slot}-" + "-".join(groups)

    otp = ''.join(secrets.choice("0123456789") for _ in range(6))
    KEYS[key] = {
        "client": "VAYU-USER",
        "slot": slot,
        "otp": otp,
        "expiry": (datetime.now() + timedelta(days=365)).isoformat(),
        "locked_to": None,
        "status": "READY"
    }
    save_keys()
    return jsonify({"key": key, "otp": otp, "expiry_days": 365, "slot": slot})

# 2. ACTIVATE
@app.route('/activate', methods=['POST'])
def activate():
    data = request.json
    key = data.get("key")
    otp = data.get("otp")
    robot_id = data.get("robot_id")

    if key not in KEYS:
        return jsonify({"result": "INVALID KEY"}), 400
    if otp != KEYS[key].get("otp"):
        return jsonify({"result": "INVALID OTP"}), 400
    if KEYS[key]["locked_to"] and KEYS[key]["locked_to"] != robot_id:
        return jsonify({"result": "KEY ALREADY USED ON ANOTHER DEVICE"}), 400

    KEYS[key]["locked_to"] = robot_id
    KEYS[key]["status"] = "ACTIVE"
    save_keys()
    return jsonify({"result": "OK - VAYU ACTIVATED", "expiry": KEYS[key]["expiry"]})

# 3. CHECK
@app.route('/check', methods=['POST'])
def check():
    data = request.json
    key = data.get("key")
    robot_id = data.get("robot_id")
    if key not in KEYS or KEYS[key]["locked_to"] != robot_id:
        return jsonify({"result": "BLOCK - UNAUTHORIZED"})
    return jsonify({"result": "OK - VAYU VERIFIED", "days_left": 365})

@app.route('/')
def home():
    return jsonify({"status": "VAYU 1.0 Server Online - By NEXL C-CORP"})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
