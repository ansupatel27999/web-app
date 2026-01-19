from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>🚀 Welcome to My Sample Web App!</h1><p>CI/CD Ready Application</p>"

@app.route("/health")
def health():
    return {"status": "UP"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
