from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit
from datetime import datetime, timezone

app = Flask(__name__)

socketio = SocketIO(app)


# -------------- RUTE ---------------
last_state = {}

@app.route("/")
def index():
    return render_template("index.html", state=last_state)

@app.post("/api/event")
def api_event():
    data = request.get_json() or {"status": "no data"}
    state = {
        "lux": float(data.get("lux", 0.0)),
        "isNight": bool(data.get("isNight", False)),
        "distanceCm": float(data.get("distanceCm", 9999.0)),
        "near": bool(data.get("near", False)),
        "noise": bool(data.get("noise", False)),
        "alarm": bool(data.get("alarm", False)),
        "device": data.get("device", "device-1"),
        "ts": datetime.now(timezone.utc).isoformat()
    }
    global last_state
    last_state=state
    socketio.emit("state", state)
    return {"status": "success"}


@app.get("/api/state")
def api_state():
    return last_state or {"status": "no data"}


if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)
