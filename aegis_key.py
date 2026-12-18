import sys, hashlib, time, os
SECRET_FILE = ".secret"
def get_secret():
    if os.path.exists(SECRET_FILE):
        return open(SECRET_FILE).read().strip()
    return "NEXL-DEFAULT-SECRET"
def make_key(slot, days):
    secret = get_secret()
    raw = f"{secret}-{slot}-{days}-{time.time()}"
    h = hashlib.sha256(raw.encode()).hexdigest().upper()
    return f"AEGIS-A{slot:02d}{days:02d}-{h[0:6]}-{h[6:12]}"
def check_key(key):
    try:
        parts = key.strip().split("-")
        if len(parts) != 4 or parts[0] != "AEGIS":
            return {"valid": False}
        meta = parts[1]
        slot = int(meta[1:3])
        days = int(meta[3:5])
        return {"valid": True, "slot": slot, "days_left": days}
    except:
        return {"valid": False}
if __name__ == "__main__":
    slot = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    days = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    key = make_key(slot, days)
    open("client_key.txt", "w").write(key)
    print(key)
