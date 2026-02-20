import streamlit as st
import pandas as pd
import numpy as np

# -------------------------
# Sidebar Navigation
# -------------------------
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Greet", "Data Viewer", "Graph", "YouTube"])

# -------------------------
# Home Page
# -------------------------
if page == "Home":
    st.title("🏠 Home Page")
    st.write("Welcome to My First Streamlit App!")
    st.write("Use the sidebar to navigate between pages.")

# -------------------------
# Greet Page
# -------------------------
elif page == "Greet":
    st.title("👋 Greeting Page")
    
    name = st.text_input("Enter your name")

    if st.button("Greet"):
        if name.strip() != "":
            st.success(f"Hello, {name}!")
        else:
            st.warning("Please enter your name first.")

# -------------------------
# Data Viewer Page
# -------------------------
elif page == "Data Viewer":
    st.title("📊 Data Viewer")

    df = pd.DataFrame(
        np.random.randn(10, 3),
        columns=["Column A", "Column B", "Column C"]
    )

    st.dataframe(df)

# -------------------------
# Graph Page
# -------------------------
elif page == "Graph":
    st.title("📈 Graph Page")

    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=["Column A", "Column B", "Column C"]
    )

    st.line_chart(chart_data)
    st.bar_chart(chart_data)

# -------------------------
# YouTube Page
# -------------------------
elif page == "YouTube":
    st.title("🎥 YouTube Video Page")
    st.write("Watch this Streamlit tutorial:")

    # Replace this link with any YouTube URL you like
    st.video("https://www.youtube.com/watch?v=VqgUkExPvLY")
    st.text_input("What's your name?")
st.text_area("Write something...")
st.number_input("Pick a number", min_value=0, max_value=100)
st.slider("Choose a range", 0, 100)
st.selectbox("Select a fruit", ["Apple", "Banana", "Mango"])
st.multiselect("Choose toppings", ["Cheese", "Tomato", "Olives"])
st.radio("Pick one", ["Option A", "Option B"])
st.checkbox("I agree to the terms")