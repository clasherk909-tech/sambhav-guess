import streamlit as st
import random

# 1. SETUP (Must be first)
st.set_page_config(page_title="sambhav.guess.com", page_icon="🎯")

# 2. INITIALIZE GAME MEMORY
if 'target' not in st.session_state:
    st.session_state.target = None
    st.session_state.level = "Menu"
    st.session_state.feedback = ""

def reset_game(new_level, target_val):
    st.session_state.target = target_val
    st.session_state.level = new_level
    st.session_state.feedback = ""

st.title("SAMBHAV.GUESS.COM")

# 3. MAIN MENU
if st.session_state.level == "Menu":
    st.subheader("Select Your Challenge")
    if st.button("Level 1 (1-100)"):
        reset_game("Level 1", random.randint(1, 100))
        st.rerun()
    if st.button("Level 1: Intimidate (1-1000)"):
        reset_game("Intimidate", random.randint(1, 1000))
        st.rerun()
    if st.button("Level 2 (Crack the Code - 3 Digits)"):
        reset_game("Level 2", "".join(map(str, random.sample(range(10), 3))))
        st.rerun()
    if st.button("Level 3 (Advanced - 4 Digits)"):
        reset_game("Level 3", "".join(map(str, random.sample(range(10), 4))))
        st.rerun()

# 4. GAME SCREENS
else:
    if st.button("← Back to Menu"):
        st.session_state.level = "Menu"
        st.rerun()

    st.write(f"### {st.session_state.level} is Active")
    
    # --- Logic for Number Guessing (L1) ---
    if st.session_state.level in ["Level 1", "Intimidate"]:
        guess = st.number_input("Enter your guess:", min_value=1, step=1, key="num_input")
        if st.button("Submit Guess"):
            if guess < st.session_state.target:
                st.session_state.feedback = f"x > {guess}"
            elif guess > st.session_state.target:
                st.session_state.feedback = f"x < {guess}"
            else:
                st.session_state.feedback = f"x = {guess}! YOU WIN!"
        st.info(st.session_state.feedback)

    # --- Logic for Code Cracking (L2 & L3) ---
    elif st.session_state.level in ["Level 2", "Level 3"]:
        size = 3 if st.session_state.level == "Level 2" else 4
        guess = st.text_input(f"Enter {size} digits:", max_chars=size, key="code_input")
        if st.button("Check Code"):
            if len(guess) == size and guess.isdigit():
                target = st.session_state.target
                if guess == target:
                    st.session_state.feedback = f"Congratulations! The no. was ({target})"
                else:
                    correct_digits = sum(1 for d in set(guess) if d in target)
                    correct_pos = sum(1 for i in range(size) if guess[i] == target[i])
                    wrong_pos = correct_digits - correct_pos
                    st.session_state.feedback = f"{correct_digits} digits correct: {correct_pos} in correct position, {wrong_pos} in wrong position"
        st.warning(st.session_state.feedback)

