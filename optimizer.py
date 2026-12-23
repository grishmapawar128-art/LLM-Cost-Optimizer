"""Core cost-estimation and model-selection logic."""
from pricing import MODEL_PRICING


def estimate_tokens(text: str) -> int:
    """Approximate English token count; actual tokenization varies by model."""
    if not text.strip():
        return 0
    # A lightweight estimate: roughly 1 token per 4 characters.
    return max(1, round(len(text) / 4))


def estimate_cost(model: str, input_tokens: int, output_tokens: int) -> float:
    """Return estimated USD cost using per-1M-token prices."""
    if model not in MODEL_PRICING:
        raise KeyError(f"Unknown model: {model}")
    rates = MODEL_PRICING[model]
    return (input_tokens * rates["input"] + output_tokens * rates["output"]) / 1_000_000


def compare_models(input_tokens: int, output_tokens: int) -> list[dict]:
    rows = []
    for model in MODEL_PRICING:
        rows.append({
            "model": model,
            "cost": estimate_cost(model, input_tokens, output_tokens),
            "input_rate": MODEL_PRICING[model]["input"],
            "output_rate": MODEL_PRICING[model]["output"],
        })
    return sorted(rows, key=lambda row: row["cost"])


def recommend_model(input_tokens: int, output_tokens: int) -> dict:
    """Recommend the lowest-cost configured model (not a quality assessment)."""
    return compare_models(input_tokens, output_tokens)[0]
