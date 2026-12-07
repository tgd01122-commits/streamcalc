import math
import re

import streamlit as st

st.set_page_config(page_title="Simple Calc", layout="centered")

SAFE_NAMES = {
    "__builtins__": {},
    "pi": math.pi,
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": lambda x: math.tan(math.radians(x)),
    "sqrt": math.sqrt,
    "root": lambda n, x: x ** (1 / n),
    "abs": abs,
}

ROWS = [
    [("sin", "sin("), ("cos", "cos("), ("tan", "tan("), ("π", "π"), ("abs", "abs("), ("ⁿ√", "root(")],
    [("√", "√("), ("x²", "^2"), ("xⁿ", "^"), ("(", "("), (")", ")"), (",", ",")],
    [("7", "7"), ("8", "8"), ("9", "9"), ("÷", "/"), ("DEL", None), ("C", None)],
    [("4", "4"), ("5", "5"), ("6", "6"), ("×", "*"), ("", None), ("", None)],
    [("1", "1"), ("2", "2"), ("3", "3"), ("−", "-"), ("", None), ("", None)],
    [("0", "0"), (".", "."), ("=", None), ("+", "+"), ("", None), ("", None)],
]


def calculate(expr):
    try:
        expr = expr.replace("π", "pi").replace("^", "**").replace("√", "sqrt")
        expr = re.sub(r"(\d|\))(pi|\(|sin|cos|tan|sqrt|root|abs)", r"\1*\2", expr)
        open_b, close_b = expr.count("("), expr.count(")")
        expr += ")" * max(0, open_b - close_b)
        res = eval(expr, SAFE_NAMES) 
        if isinstance(res, float) and res.is_integer():
            res = int(res)
        return str(res)
    except Exception:
        return "0"


st.session_state.expr = "0"

st.title("공학용 계산기")


@st.fragment()
def calculator():
    display = st.empty() 

    for r, row in enumerate(ROWS):
        cols = st.columns(len(row))
        for c, (label, value) in enumerate(row):
            if not label:
                continue
            kind = "primary" if label == "=" else "secondary"
            if cols[c].button(label, key=f"btn_{r}_{c}", type=kind, use_container_width=True):
                expr = st.session_state.expr
                if label == "DEL":
                    st.session_state.expr = "0" if len(expr) <= 1 else expr[:-1]
                elif label == "C":
                    st.session_state.expr = "0"
                elif label == "=":
                    st.session_state.expr = calculate(expr)
                else:
                    st.session_state.expr = value if expr == "0" else expr + value

    display.code(st.session_state.expr, language=None)


calculator()
