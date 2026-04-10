import streamlit as st
import tiktoken

st.title("🧠 Token App")

# Model selector
model = st.selectbox("Choose your model:", [
    "gpt-4",
    "gpt-3.5-turbo",
    "gpt-4-turbo"
])

# Cost per 1000 tokens per model
model_costs = {
    "gpt-4": 0.03,
    "gpt-3.5-turbo": 0.002,
    "gpt-4-turbo": 0.01
}

# Budget input
budget_tzs = st.number_input("Your budget (TZS):", min_value=0.0, value=100.0)
usd_to_tzs = 2600
budget_usd = budget_tzs / usd_to_tzs

text = st.text_area("Enter your prompt:", key="main_input")

if st.button("🔍 Analyze Tokens"):
    if text.strip() == "":
        st.error("Please enter some text first!")
    else:
        enc = tiktoken.encoding_for_model(model)
        tokens = enc.encode(text)

        cost_per_1000 = model_costs[model]
        cost = (len(tokens) / 1000) * cost_per_1000
        cost_tzs = cost * usd_to_tzs

        st.write("### 📊 Token Count")
        st.write(len(tokens))

        st.write("### 💰 Estimated Cost (USD)")
        st.write(f"${cost:.6f}")

        st.write("### 💰 Estimated Cost (TZS)")
        st.write(f"TZS {cost_tzs:.4f}")

        if cost > budget_usd:
            st.warning("⚠️ Your prompt is too expensive! Shortening it...")

            max_tokens = int((budget_usd / cost_per_1000) * 1000)
            shortened_tokens = tokens[:max_tokens]
            shortened_text = enc.decode(shortened_tokens)

            st.write("### ✂️ Shortened Prompt:")
            st.info(shortened_text)

            new_cost = (len(shortened_tokens) / 1000) * cost_per_1000
            st.write(f"New cost: ${new_cost:.6f} / TZS {new_cost * usd_to_tzs:.4f}")
        else:
            st.success("✅ Prompt fits within your budget!")