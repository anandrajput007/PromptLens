import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st

from app.analyzer import analyze_prompt
from app.utils import calculate_prompt_score
from app.suggestions import generate_suggestions


st.set_page_config(
    page_title="PromptLens",
    layout="wide"
)

st.title("🔍 PromptLens - Prompt Analyzer")

st.markdown("Analyze and improve your AI prompts.")

prompt = st.text_area(
    "Paste your prompt here",
    height=200
)

if st.button("Analyze Prompt"):

    analysis = analyze_prompt(prompt)

    score = calculate_prompt_score(
        analysis["word_count"],
        analysis["sentence_count"]
    )

    suggestions = generate_suggestions(prompt)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Words", analysis["word_count"])
    col2.metric("Characters", analysis["char_count"])
    col3.metric("Sentences", analysis["sentence_count"])
    col4.metric("Prompt Score", f"{score}/100")

    st.divider()

    st.subheader("📊 Prompt Analysis")

    st.write("Average sentence length:", analysis["avg_sentence_length"])

    st.subheader("💡 Suggestions")

    for s in suggestions:
        st.write("•", s)