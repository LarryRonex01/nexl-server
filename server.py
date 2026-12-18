from flask import Flask, request, jsonify
from aegis_key import check_key
import os
app = Flask(__name__)
@app.route('/', methods=['GET'])
def home():
    return jsonify({"status": "NEXL Server Online"})
@app.route('/check', methods=['POST'])
def check():
    key = request.get_json().get('key', '')
    r = check_key(key)
    if r.get('valid'):
        return jsonify({"status": "VALID", "slot": r['slot'], "days_left": r['days_left']})
    return jsonify({"status": "INVALID", "reason": "Fake Key"}), 403
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
