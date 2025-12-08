# pages/1_Result.py
import streamlit as st

st.set_page_config(page_title="Result")

st.title("🩺 Prediction Result")

if "user" not in st.session_state or not st.session_state["user"]:
    st.warning("You must login first.")
    st.stop()

if "user_input" not in st.session_state or not st.session_state["user_input"]:
    st.warning("No user input found. Go to the main page.")
    st.stop()

data = st.session_state["user_input"]

st.subheader("Your Submitted Details")
st.json(data)

# -------------------------
# DUMMY PREDICTION
# -------------------------
st.subheader("Prediction")
st.info("⚠ No model connected yet. This is a placeholder.")
st.success("Predicted Result: (Dummy) No Heart Disease Detected")
