from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to my DevOps Flask Application!</h1>"

@app.route("/health")
def health():
    return jsonify(status="healthy")

@app.route("/about")
def about():
    return jsonify(
        application="flask-devops-app",
        purpose="DevOps Assignment"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)