from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Flask CI/CD Pipeline Running Successfully!"

@app.route("/version")
def version():
    return jsonify({"version": "1.0.1", "status": "running"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

