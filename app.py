
from flask import Flask, render_template, jsonify, request
from randomizer import leagOfRand

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate")
def generate():
    difficulty = request.args.get("difficulty", default=1, type=int)

    include_champion = request.args.get(
        "include_champion", "true"
    ).lower() == "true"

    if not include_champion and difficulty == 1:
        return jsonify({
        "error": "Random Champion must be enabled for difficulty 1."
    }), 400
    
    build = leagOfRand(difficulty)

    if not include_champion:
        build.pop("Champion", None)

    return jsonify(build)


if __name__ == "__main__":
    app.run(debug=True)
