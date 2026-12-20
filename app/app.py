from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def index():
    return jsonify(message="Cloud operations demo application", status="ok")

@app.get("/health")
def health():
    return jsonify(status="healthy"), 200

if __name__ == "__main__":
    # Local demo only. Use a production WSGI server for real deployments.
    app.run(host="0.0.0.0", port=5000)
