from flask import Flask , render_template , jsonify , request
from randomizer import leagOfRand

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate")
def generate():
    difficulty = request.args.get("difficulty", default=1, type=int)
    build = leagOfRand(difficulty)
    return jsonify(build)


if __name__ == "__main__":
    app.run(debug=True)

#end