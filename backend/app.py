from flask import Flask, jsonify
import json
from analysis_pipeline.generate_results import run_pipeline
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


@app.route("/api/run-pipeline")
def run_and_return_results():
    run_pipeline()
    return jsonify({"message": "Pipeline executed and data saved."})

@app.route("/api/change-points")
def get_change_points():
    with open("results/change_points.json") as f:
        return jsonify(json.load(f))

@app.route("/api/event-impact")
def get_event_impact():
    with open("results/matched_events.json") as f:
        return jsonify(json.load(f))

if __name__ == "__main__":
    app.run(debug=True)
