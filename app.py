from flask import Flask , render_template , jsonify
from randomizer import leagOfRand

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate")
def generate():
    build = leagOfRand(7)
    return jsonify(build)


if __name__ == "__main__":
    app.run(debug=True)