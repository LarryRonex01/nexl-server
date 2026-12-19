# app.py - STEP 1 ONLY - Test Version
from flask import Flask, request, jsonify
import secrets, os, json
from datetime import datetime, timedelta

app = Flask(__name__)

# Transplant Database - I will do the original dub later.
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

# 1. MAKE KEY - Teri permission se
@app.route('/make_key', methods=['POST'])
def make_key():
    data = request.json or {}
    slot = data.get("slot", "AEGIS").upper()
    chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    groups = []
    for i in range(4):
        g = ''.join(secrets.choice(chars) for _ in range(5))
        groups.append(g)
    key = f"{slot}-" + "-".join(groups)
    otp = ''.join(secrets.choice("0123456789") for _ in range(6))
    KEYS[key] = {
        "client": "TEXAS",
        "slot": slot,
        "otp": otp,
        "expiry": (datetime.now() + timedelta(days=365)).isoformat(),
        "locked_to": None,
        "status": "READY"
    }
        save_keys()
    return jsonify({"key": key, "otp": otp, "expiry_days": 365, "slot": slot})
# 2. PEHLI ACTIVATION - Fake OTP = 123456
@app.route('/activate', methods=['POST'])
def activate():
    data = request.json
    key = data.get("key")
    otp = data.get("otp")
    robot_id = data.get("robot_id") # Fake TPM ID

    if key not in KEYS:
        return jsonify({"result": "NAKLI KEY"}), 400
    if otp != KEYS[key].get("otp"):
        return jsonify({"result": "OTP GALAT - Texas wala nahi hai"}), 400
    if KEYS[key]["locked_to"] and KEYS[key]["locked_to"] != robot_id:
        return jsonify({"result": "YE KEY DUSRE ROBOT KI HAI - LOCKED"}), 400

    KEYS[key]["locked_to"] = robot_id
    KEYS[key]["status"] = "ACTIVE"
    save_keys()
    return jsonify({"result": "ASLI HAI - ACTIVATED", "expiry": KEYS[key]["expiry"]})

# 3. HAR BAAR CHECK - Fake Challenge
@app.route('/check', methods=['POST'])
def check():
    data = request.json
    key = data.get("key")
    robot_id = data.get("robot_id")
    if key not in KEYS or KEYS[key]["locked_to"] != robot_id:
        return jsonify({"result": "BLOCK - CHORI WALI KEY"})
    return jsonify({"result": "OK - ASLI ROBOT", "days_left": 365})

@app.route('/')
def home():
    return jsonify({"status": "NEXL Server Online - STEP 1"})

if __name__ == '__main__': 
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
