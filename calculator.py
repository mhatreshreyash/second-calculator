# app.py
import streamlit as st
import sympy as sp

st.set_page_config(page_title="Scientific Calculator", page_icon="🔢")

st.title("🔢 Scientific Calculator")
st.write("Supports scientific functions like sin, cos, tan, log, sqrt, factorial, pi, e and more.")

# SymPy allowed symbols and functions
safe_dict = {
    "sin": sp.sin, "cos": sp.cos, "tan": sp.tan,
    "asin": sp.asin, "acos": sp.acos, "atan": sp.atan,
    "log": sp.log, "ln": sp.log,
    "sqrt": sp.sqrt,
    "pi": sp.pi, "e": sp.E,
    "abs": sp.Abs,
    "factorial": sp.factorial,
    "pow": sp.Pow
}

expr = st.text_input(
    "Enter Expression",
    placeholder="e.g., sin(pi/2) + sqrt(25) * log(10)"
)

if st.button("Calculate"):
    if expr.strip() == "":
        st.warning("Please enter an expression.")
    else:
        try:
            parsed = sp.sympify(expr, locals=safe_dict)
            result = parsed.evalf()
            st.success(f"Result: {result}")
        except Exception as e:
            st.error(f"Invalid expression: {e}")

# Examples
st.markdown("### Examples")
st.code("sin(pi/2)")
st.code("sqrt(49)")
st.code("log(10)")
st.code("factorial(5)")
st.code("2**8 + cos(0)")

