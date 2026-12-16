import json
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Agent Evals Harness", layout="wide")
st.title("Agent Evals and Assurance Harness")

tab1, tab2 = st.tabs(["Results", "Regression v1 vs v2"])

with tab1:
    try:
        with open("results/results_v2.json") as f:
            df = pd.DataFrame(json.load(f))
        st.dataframe(df, use_container_width=True)
    except FileNotFoundError:
        st.info("No results yet. Run the harness and commit results/results_v2.json.")
