from flask import Flask, request, jsonify
from flask_cors import CORS
from workflows.review_workflow import ReviewWorkflow

app = Flask(__name__)
CORS(app)

workflow = ReviewWorkflow()

@app.route("/review", methods=["POST"])
def review():
    data = request.json
    prd_content = data.get("prd")
    result = workflow.run(prd_content)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
