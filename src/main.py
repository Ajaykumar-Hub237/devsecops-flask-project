from flask import Flask, request
from config import app_config
import subprocess

app = Flask(__name__)

@app.route('/')
def home():
    return {
        "app_name": app_config.get("app.name"),
        "status": "Secure-Build-Check"
    }, 200

@app.route('/api/check')
def security_hole():
    # Practice kosam unchina 'Command Injection' vulnerability
    ip_address = request.args.get('ip')
    # Bandit scanner deenni 'shell=True' valla catch chestundi
    process = subprocess.check_output(f"ping -c 1 {ip_address}", shell=True)
    return {"output": process.decode()}, 200

if __name__ == '__main__':
    port = int(app_config.get("server.port", 5000))
    app.run(host='0.0.0.0', port=port)