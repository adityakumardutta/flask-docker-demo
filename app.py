from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to My Flask DevOps Application!"
@app.route("/about")
def about():
    return "This is my Flask DevOps Project."
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)