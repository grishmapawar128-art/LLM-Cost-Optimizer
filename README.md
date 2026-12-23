# LLM Cost Optimizer

A beginner-friendly Python + Flask web app that estimates prompt tokens, calculates estimated LLM request costs, compares configured model prices, and recommends the lowest-cost configured option.

## Features
- Prompt token estimation (simple character-based approximation)
- Input and output token cost calculation
- Cost comparison across multiple configured models
- Lowest-cost recommendation
- Editable pricing table
- Responsive dark dashboard
- No API key required; calculations run locally

## Project structure
```text
llm_cost_optimizer/
├── app.py
├── optimizer.py
├── pricing.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Run on Windows (VS Code)

1. Install Python 3.10 or newer.
2. Extract the ZIP file.
3. Open the `llm_cost_optimizer` folder in VS Code.
4. Open Terminal → New Terminal.
5. Create a virtual environment:

   ```powershell
   py -m venv venv
   ```

6. Activate it:

   ```powershell
   .\\venv\\Scripts\\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in that terminal:
   `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

7. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

8. Start the app:

   ```powershell
   python app.py
   ```

9. Open `http://127.0.0.1:5000` in your browser.

## How cost is calculated

For each model:

```text
estimated cost (USD) =
(input tokens × input price per 1M
 + output tokens × output price per 1M) / 1,000,000
```

The token estimator uses approximately one token per four characters. This is only a rough estimate; tokenization differs by model, language, and content.

## Update model pricing

Edit `pricing.py`. Prices are illustrative sample values and are not live provider prices. Replace them with verified prices for your chosen providers/models, making sure rates are expressed in USD per one million tokens.

Example:

```python
MODEL_PRICING = {
    "My Model": {"input": 0.50, "output": 1.50},
}
```

## Important limitations
- Does not call an LLM provider or send your prompt anywhere.
- Does not fetch live pricing automatically.
- Recommends by price only, not by quality or task performance.
- Does not include cached input, tools, image/audio tokens, batch discounts, taxes, or provider-specific fees.

## Future improvements
- Integrate official provider tokenizers.
- Add live pricing ingestion with source timestamps.
- Add quality/latency benchmarks and task-based routing.
- Add monthly budget tracking and CSV export.
- Add provider API integrations with secure environment-variable keys.

## Learning outcomes
You will practice Python functions, dictionaries, sorting, Flask routes, HTML forms, Jinja templates, CSS, virtual environments, and cost calculations.
