from flask import Flask, render_template, request, jsonify
from routing import AmbulanceGraph
import os

app = Flask(__name__)

graph = AmbulanceGraph()
graph.load_graph("graph_data.csv")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/route", methods=["POST"])
def route():
    data = request.json
    start = data["start"]
    end = data["end"]
    traffic = float(data["traffic"])

    path, cost = graph.shortest_path(start, end, traffic)

    return jsonify({
        "path": path,
        "cost": cost
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)