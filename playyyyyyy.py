import streamlit as st
import random

st.set_page_config(page_title="Mystery Game", page_icon="🧩")

st.title("🧩 Something is Going On...")
st.write("Try interacting below. Maybe you'll figure it out 👀")

# Initialize session state
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.finished = False

# Input from user
user_input = st.number_input("Enter something:", min_value=1, max_value=100, step=1)

if st.button("Submit"):
    if not st.session_state.finished:
        st.session_state.attempts += 1
        
        if user_input < st.session_state.number:
            st.warning("Hmm... that feels a bit low 🤔")
        elif user_input > st.session_state.number:
            st.warning("That seems a bit high 😶")
        else:
            st.success(f"You figured it out in {st.session_state.attempts} tries 🎉")
            st.session_state.finished = True

# Restart option
if st.session_state.finished:
    if st.button("Play Again 🔄"):
        st.session_state.number = random.randint(1, 100)
        st.session_state.attempts = 0
        st.session_state.finished = False
        st.experimental_rerun()
