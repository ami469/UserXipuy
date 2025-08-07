from flask import Flask, jsonify
import os
import signal
import psutil
from threading import Thread

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>✅ UBot Panel Aktif</h1>
    <ul>
        <li><a href='/status'>📊 Status</a></li>
        <li><a href='/restart'>🔄 Restart Bot</a></li>
        <li><a href='/update'>⬆️ Update Bot</a></li>
        <li><a href='/logs'>📜 Logs</a></li>
        <li><a href='/ping'>📶 Ping</a></li>
    </ul>
    """

@app.route("/status")
def status():
    # Check if main.py process is running
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        if 'main.py' in ' '.join(proc.info.get('cmdline', [])):
            return jsonify({
                "status": "running",
                "pid": proc.info['pid'],
                "memory": f"{proc.memory_info().rss / 1024 / 1024:.1f} MB"
            })
    return jsonify({"status": "stopped"})

@app.route("/logs")
def logs():
    try:
        with open('bot.log', 'r') as f:
            logs = f.readlines()[-50:]  # Last 50 lines
        return "<pre>" + "".join(logs) + "</pre>"
    except:
        return "❌ Log file tidak ditemukan"

def run():
    app.run(host="0.0.0.0", port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()
