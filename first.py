"""
Simple Calculator Streamlit App
Single-file Streamlit application suitable for pushing to GitHub and deploying on share.streamlit.io

How to deploy:
1. Create a new GitHub repository and add this file at the root (e.g. simple_streamlit_calculator.py).
2. Go to https://share.streamlit.io, sign in with GitHub and choose your repo/branch and the file path.
3. Streamlit will build and publish your app.

Requirements: streamlit
Run locally: streamlit run simple_streamlit_calculator.py
"""

import streamlit as st
import math

st.set_page_config(page_title="Simple Calculator", layout="centered")

# --- Helpers ---
def compute(a, b, op):
    try:
        if op == "+":
            return a + b
        if op == "-":
            return a - b
        if op == "×" or op == "*":
            return a * b
        if op == "÷" or op == "/":
            return a / b
        if op == "^":
            return a ** b
        if op == "%":
            return a % b
        return "?"
    except Exception as e:
        return f"Error: {e}"

# --- UI ---
st.title("🧮 Simple Calculator")
st.write("A small Streamlit app — copy this file to a GitHub repo and deploy on share.streamlit.io")

col1, col2 = st.columns([1, 1])
with col1:
    mode = st.radio("Mode", ["Basic", "Scientific"], horizontal=True)

# Input area
with st.form(key="calc_form"):
    if mode == "Basic":
        a = st.number_input("First number", value=0.0, format="%f")
        b = st.number_input("Second number", value=0.0, format="%f")
        op = st.selectbox("Operation", ["+", "-", "×", "÷", "^", "%"]) 
    else:
        # Scientific: single-input functions or binary
        sci_type = st.selectbox("Scientific type", ["Unary (sqrt, sin, cos, log)", "Binary (power, mod)"])
        if sci_type.startswith("Unary"):
            x = st.number_input("Input", value=0.0, format="%f")
            op = st.selectbox("Function", ["sqrt", "sin", "cos", "tan", "log10", "ln", "abs"]) 
            a = x
            b = None
        else:
            a = st.number_input("First number", value=0.0, format="%f")
            b = st.number_input("Second number", value=0.0, format="%f")
            op = st.selectbox("Operation", ["^", "%", "+", "-", "×", "÷"]) 

    submitted = st.form_submit_button("Calculate")

# Initialize history in session_state
if "history" not in st.session_state:
    st.session_state.history = []

result = None
if submitted:
    if mode == "Basic":
        result = compute(a, b, op)
        st.session_state.history.append(f"{a} {op} {b} = {result}")
    else:
        # scientific
        if 'b' in locals() and b is not None:
            result = compute(a, b, op)
            st.session_state.history.append(f"{a} {op} {b} = {result}")
        else:
            # unary
            try:
                if op == "sqrt":
                    result = math.sqrt(a)
                elif op == "sin":
                    result = math.sin(a)
                elif op == "cos":
                    result = math.cos(a)
                elif op == "tan":
                    result = math.tan(a)
                elif op == "log10":
                    result = math.log10(a)
                elif op == "ln":
                    result = math.log(a)
                elif op == "abs":
                    result = abs(a)
                else:
                    result = "?"
                st.session_state.history.append(f"{op}({a}) = {result}")
            except Exception as e:
                result = f"Error: {e}"
                st.session_state.history.append(result)

# Show result
if result is not None:
    st.subheader("Result")
    st.code(result)

# History and utility
st.markdown("---")
st.subheader("History")
if len(st.session_state.history) == 0:
    st.info("No calculations yet — use the form above.")
else:
    for i, item in enumerate(reversed(st.session_state.history[-20:])):
        st.write(f"{len(st.session_state.history)-i}. {item}")

col_a, col_b = st.columns(2)
with col_a:
    if st.button("Clear history"):
        st.session_state.history = []
        st.experimental_rerun()
with col_b:
    if st.button("Copy last result"):
        if len(st.session_state.history) > 0:
            last = st.session_state.history[-1]
            # attempt to parse last number
            try:
                val = last.split('=')[-1].strip()
                st.write("Last result:", val)
                st.experimental_set_query_params(last=val)
                st.success("Last result set to query params (useful for deep links)")
            except Exception:
                st.warning("Couldn't copy last result")

st.markdown("\n---\nMade with ❤️ using Streamlit")
