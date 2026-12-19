import os
from flask import Flask, jsonify, request
from flask_cors import CORS

OWNER = "@mehedi2only"
app = Flask(__name__)
app.json.sort_keys = False
CORS(app, resources={r"/*": {"origins": "*"}})

def valid_uid(uid):
    return isinstance(uid, str) and uid.isascii() and uid.isdigit() and 5 <= len(uid) <= 15

@app.get("/")
def index():
    return jsonify({
        "status": "online",
        "api_name": "DARKBYTE Free Fire Player Info API",
        "version": "1.0",
        "access": "Starter project",
        "how_to_use": {
            "query": "/info?uid=PLAYER_UID",
            "path": "/info/PLAYER_UID",
            "post": "POST /info with JSON {\"uid\":\"PLAYER_UID\"}"
        },
        "notes": ["Starter API; authorized player-data provider is not configured."],
        "credits": {"owner": OWNER, "developer": OWNER, "community": "DARKBYTE COMMUNITY"},
        "dev": OWNER
    })

@app.get("/health")
def health():
    return jsonify({"status": "ok", "dev": OWNER})

@app.route("/info", methods=["GET", "POST"])
@app.get("/info/<uid>")
def info(uid=None):
    if uid is None:
        if request.method == "POST":
            body = request.get_json(silent=True) or {}
            uid = str(body.get("uid", ""))
        else:
            uid = str(request.args.get("uid", ""))

    if not valid_uid(uid):
        return jsonify({"status": "error", "message": "Invalid UID", "dev": OWNER}), 400

    return jsonify({
        "status": "error",
        "uid": uid,
        "message": "No authorized player-data provider is configured yet.",
        "dev": OWNER
    }), 501

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 8000)), threaded=True)
