# app.py
import streamlit as st
import sympy as sp
from math import *

st.set_page_config(page_title="Scientific Calculator", page_icon="🔢")

st.title("🔢 Scientific Calculator")
st.write("Supports scientific functions like sin, cos, tan, log, sqrt, factorial, pi, e and more.")

# Allowed safe functions & constants
safe_locals = {
    "sin": sin, "cos": cos, "tan": tan,
    "asin": asin, "acos": acos, "atan": atan,
    "log": log, "log10": log10, "sqrt": sqrt,
    "pi": pi, "e": e, "abs": abs, "pow": pow,
    "factorial": factorial
}

# Input field
expr = st.text_input("Enter Expression", placeholder="e.g., sin(pi/2) + sqrt(25) * log(10)")

if st.button("Calculate"):
    if expr.strip() == "":
        st.warning("Please enter an expression.")
    else:
        try:
            result = eval(expr, {"__builtins__": None}, safe_locals)
            st.success(f"Result: {result}")
        except Exception as e:
            st.error(f"Error: Invalid expression ({e})")

# Examples
st.markdown("### Examples")
st.code("sin(pi/2)")
st.code("sqrt(49)")
st.code("log(10)")
st.code("factorial(5)")
st.code("2**8 + cos(0)")
