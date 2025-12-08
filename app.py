# app.py
import streamlit as st
from auth import login_user, signup_user

st.set_page_config(page_title="Heart Disease Prediction")

# Initialize session
if "user" not in st.session_state:
    st.session_state["user"] = None
if "user_input" not in st.session_state:
    st.session_state["user_input"] = {}

# Sidebar auth
st.sidebar.title("Account")

if st.session_state["user"]:
    st.sidebar.success(f"Logged in as {st.session_state['user']['email']}")
    if st.sidebar.button("Logout"):
        st.session_state["user"] = None
        st.rerun()

else:
    auth_choice = st.sidebar.radio("Login or Signup", ["Login", "Signup"])

    if auth_choice == "Login":
        email = st.sidebar.text_input("Email")
        password = st.sidebar.text_input("Password", type="password")
        if st.sidebar.button("Login"):
            ok, user = login_user(email, password)
            if ok:
                st.session_state["user"] = user
                st.sidebar.success("Logged in!")
                st.rerun()

            else:
                st.sidebar.error(user)

    if auth_choice == "Signup":
        name = st.sidebar.text_input("Name")
        email = st.sidebar.text_input("Email")
        password = st.sidebar.text_input("Password", type="password")
        if st.sidebar.button("Create Account"):
            ok, msg = signup_user(email, password, name)
            if ok:
                st.sidebar.success(msg)
            else:
                st.sidebar.error(msg)

# Main page
st.title("Heart Disease Prediction System.")
st.write("Fill the form after logging in.")

if not st.session_state["user"]:
    st.warning("You must login to continue.")
    st.stop()

# Input form
st.subheader("Enter Patient Details")

age = st.number_input("Age", min_value=1, max_value=120)
gender = st.selectbox("Gender", ["Male", "Female"])
chol = st.number_input("Cholesterol", min_value=50, max_value=700)
bp = st.number_input("Blood Pressure", min_value=50, max_value=250)
chest_pain = st.selectbox("Chest Pain Type", ["Typical", "Atypical", "Non-anginal", "Asymptomatic"])
max_hr = st.number_input("Max Heart Rate", min_value=60, max_value=220)

# NEW: ECG File Upload (.bin file)
st.subheader("Upload ECG Data")
ecg_file = st.file_uploader("Upload ECG file (.dat only)", type=["dat"])

if ecg_file is not None:
    st.success("ECG file uploaded successfully!")
    st.write(f"File name: {ecg_file.name}")
    st.write(f"File size: {ecg_file.size} bytes")

if st.button("Submit"):
    if ecg_file is None:
        st.error("Please upload an ECG .bin file before submitting.")
        st.stop()

    # Save form + binary to session state
    st.session_state["user_input"] = {
        "age": age,
        "gender": gender,
        "chol": chol,
        "bp": bp,
        "chest_pain": chest_pain,
        "max_hr": max_hr,
        "ecg_file_name": ecg_file.name,
        "ecg_file_bytes": ecg_file.getvalue()  # store raw bytes
    }

    st.success("Details + ECG file saved! Open Result Page.")
    st.page_link("pages/1_Result.py", label="➡ Go to Result Page")