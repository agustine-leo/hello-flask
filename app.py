from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello():
    return "<h1>Hello from platform-engine!</h1>\n"


@app.route("/health")
def health():
    return {"ok": True}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
