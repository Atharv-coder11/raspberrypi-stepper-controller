"""
Flask web dashboard for controlling a stepper motor over Wi-Fi from a
Raspberry Pi, with live position feedback.

Run with:  python app.py
Then open: http://<raspberry-pi-ip>:5000  from any device on the same network
"""

from flask import Flask, jsonify, request, render_template

import config
from motor import driver

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/position")
def api_position():
    return jsonify({
        "steps": driver.position.steps,
        "degrees": round(driver.position.degrees, 2),
        "revolutions": round(driver.position.revolutions, 4),
    })


@app.route("/api/move", methods=["POST"])
def api_move():
    data = request.get_json(force=True)
    steps = int(data.get("steps", 0))
    speed = int(data.get("speed", config.DEFAULT_SPEED_SPS))
    driver.move_steps_async(steps, speed_sps=speed)
    return jsonify({"status": "moving", "steps": steps, "speed": speed})


@app.route("/api/reset", methods=["POST"])
def api_reset():
    driver.position.reset()
    return jsonify({"status": "reset"})


if __name__ == "__main__":
    driver.setup()
    try:
        app.run(host=config.HOST, port=config.PORT, debug=config.DEBUG)
    finally:
        driver.cleanup()
