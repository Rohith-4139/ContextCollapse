from flask import Flask, request, jsonify
from context_distiller import distill_context

app = Flask(__name__)

@app.route("/distill", methods=["POST"])
def distill():
    data = request.json
    context = data.get("context", "")
    if not context:
        return jsonify({"error": "No context provided"}), 400
    return jsonify({"result": distill_context(context)})

if __name__ == "__main__":
    app.run(debug=True)
