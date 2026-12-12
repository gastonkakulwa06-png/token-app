# Token Cost Estimator

A small Streamlit application that estimates the token count and approximate text-processing cost for selected language-model encodings.

## Features

- Select a supported model name.
- Enter text for tokenization.
- Count tokens using `tiktoken`.
- Estimate cost using the application's configured per-token rates.
- Convert the estimate to Tanzanian shillings using a configured exchange-rate assumption.
- Display a shortened token sequence when the entered text exceeds the supplied budget.

## Technology

- Python
- Streamlit
- tiktoken

## Run locally

```bash
git clone https://github.com/gastonkakulwa06-png/token-app.git
cd token-app
python -m venv .venv
pip install -r requirements.txt
streamlit run app.py
```

## Important assumptions

The model prices and USD/TZS exchange rate are hardcoded illustrative assumptions in the current implementation. They may not reflect current provider pricing or exchange rates. Verify current rates before using the estimates for budgeting.

Token counts depend on the selected tokenizer and model mapping. The shortened text is a token-based truncation, not a semantic summary.

## Project status

A learning prototype demonstrating tokenization, basic cost estimation and a simple Streamlit interface.