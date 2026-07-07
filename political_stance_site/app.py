# app.py
import streamlit as st
from src.text_utils import detect_figure
from src.stance_model import predict_stance
from src.tweet_scraper import fetch_tweet_stats

st.set_page_config(page_title="Political Stance Detector", layout="wide")

st.title("🗳️ Political Stance Detection App")
st.markdown("Analyze a text and see its stance toward political figures in real time.")

text = st.text_area("Enter a tweet or statement:", "")

if st.button("Analyze"):
    if text.strip() == "":
        st.warning("Please enter a valid text.")
    else:
        figure = detect_figure(text)
        stance, confidence = predict_stance(text)
        stats = fetch_tweet_stats(figure)

        st.subheader("🔍 Analysis Results")
        st.write(f"**Detected Figure:** {figure}")
        st.write(f"**Predicted Stance:** {stance}")

        st.write("**Confidence:**")
        st.json(confidence)

        st.subheader("Engagement Metrics (Simulated / Real):")

        if isinstance(stats, dict):
            st.json(stats)
        else:
            st.warning("No engagement data available.")


st.caption("Built with ❤️ using Streamlit, Transformers, and snscrape.")
