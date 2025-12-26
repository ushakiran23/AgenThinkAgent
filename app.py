import streamlit as st
import requests
import json

st.set_page_config(page_title="🧠 Code Smell Detection Agent", layout="centered")


st.title("🧠 Code Smell Detection Agent")
st.caption("Analyze your Python code for potential issues like long functions, deep nesting, or unused imports.")

# Choose input type
option = st.radio("Choose how you want to analyze:", ["Paste Code", "Upload File"])

# --------------------------------
# PASTE CODE OPTION
# --------------------------------
if option == "Paste Code":
    code = st.text_area("Paste your Python code here:", height=250, placeholder="Write or paste your Python code here...")

    if st.button("Analyze Code"):
        if code.strip():
            with st.spinner("Analyzing code... please wait ⏳"):
                try:
                    # Send JSON to FastAPI backend
                    response = requests.post(
                        "http://127.0.0.1:8000/execute",
                        headers={"Content-Type": "application/json"},
                        data=json.dumps({"code_snippet": code})
                    )

                    if response.status_code == 200:
                        result = response.json()
                        st.success("✅ Analysis Complete!")
                        st.code(json.dumps(result, indent=2), language="json")
                    else:
                        st.error(f"❌ Error: {response.status_code}")
                        st.text(response.text)
                except Exception as e:
                    st.error(f"⚠️ Connection error: {e}")
        else:
            st.warning("⚠️ Please paste some code first.")

# --------------------------------
# UPLOAD FILE OPTION
# --------------------------------
elif option == "Upload File":
    uploaded_file = st.file_uploader("Upload a Python (.py) file", type=["py"])
    if uploaded_file is not None and st.button("Analyze File"):
        with st.spinner("Analyzing uploaded file... please wait ⏳"):
            try:
                files = {"file": uploaded_file.getvalue()}
                response = requests.post("http://127.0.0.1:8000/analyze", files=files)
                if response.status_code == 200:
                    result = response.json()
                    st.success("✅ Analysis Complete!")
                    st.code(json.dumps(result, indent=2), language="json")
                else:
                    st.error(f"❌ Error: {response.status_code}")
                    st.text(response.text)
            except Exception as e:
                st.error(f"⚠️ Connection error: {e}")
