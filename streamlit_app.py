import streamlit as st

st.set_page_config(page_title="My New App", page_icon="🎈")

st.title("🎈 My new app")

st.write(
    "Let's start building! For help and inspiration, [explore the Streamlit documentation](https://docs.streamlit.io/)."
)

if st.button("Celebrate your progress!", help="Click to see a celebration!"):
    st.balloons()
    st.toast("Success! You've started building your app. 🎈")
