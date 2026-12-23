from flask import Flask, render_template, request
from optimizer import estimate_tokens, estimate_cost, compare_models, recommend_model
from pricing import MODEL_PRICING

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    if request.method == "POST":
        prompt = request.form.get("prompt", "").strip()
        completion_tokens_raw = request.form.get("completion_tokens", "500")
        try:
            completion_tokens = int(completion_tokens_raw)
            if completion_tokens < 0:
                raise ValueError
            if not prompt:
                raise ValueError("Please enter a prompt.")
            input_tokens = estimate_tokens(prompt)
            result = {
                "input_tokens": input_tokens,
                "completion_tokens": completion_tokens,
                "comparison": compare_models(input_tokens, completion_tokens),
                "recommendation": recommend_model(input_tokens, completion_tokens),
            }
        except ValueError as exc:
            error = str(exc) or "Completion tokens must be a non-negative whole number."
    return render_template("index.html", models=MODEL_PRICING, result=result, error=error)

if __name__ == "__main__":
    app.run(debug=True)
