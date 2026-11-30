import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    msg = os.environ.get('APP_MESSAGE', 'Default Message')
    env = os.environ.get('APP_ENV', 'development')
    return jsonify({
        "status": "ok",
        "version": "v2.0 (Updated!)",
        "environment": env,
        "message": msg
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)