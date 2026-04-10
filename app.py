from flask import Flask, render_template, request, jsonify
from routing import AmbulanceGraph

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
    app.run(debug=True)