import streamlit as st
import random

# Title
st.title("🎯 Guess the Number Game")

# Initialize session state
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 20)
if "attempts" not in st.session_state:
    st.session_state.attempts = 0
if "game_over" not in st.session_state:
    st.session_state.game_over = False

# Instructions
st.write("I'm thinking of a number between 1 and 100. Can you guess it?")

# Input for the user's guess
guess = st.number_input("Enter your guess:", min_value=1, max_value=20, step=1)

# Guess button
if st.button("Submit Guess"):
    if not st.session_state.game_over:
        st.session_state.attempts += 1
        if guess < st.session_state.number:
            st.info("Too low! Try again. 🔽")
        elif guess > st.session_state.number:
            st.info("Too high! Try again. 🔼")
        else:
            st.success(f"🎉 Correct! You guessed it in {st.session_state.attempts} attempts!")
            st.session_state.game_over = True
    else:
        st.warning("Game is over! Click restart to play again.")

# Restart button
if st.button("🔄 Restart Game"):
    st.session_state.number = random.randint(1, 20)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.experimental_rerun()

# Show attempts
st.write(f"Attempts: {st.session_state.attempts}")
