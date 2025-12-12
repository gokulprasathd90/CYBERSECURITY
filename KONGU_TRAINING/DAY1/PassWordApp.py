import streamlit as st
import re

def check_strength(password):
    score = 0
    suggestion = []
    if len(password) >= 8:
        score += 1
    else:
        suggestion.append("Use at least 8 characters.")
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestion.append("Include at least one uppercase letter.")
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestion.append("Include at least one lowercase letter.")
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestion.append("Include at least one digit.")
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestion.append("Include at least one special character.")
    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"
    return strength, suggestion, score
st.title("Password strength Checking: ")
st.write("Enter your password to check its strength:")
password = st.text_input("Password:", type="password")
if password:
    strength, suggestions, score = check_strength(password)
    st.write(f"Password Strength: *{strength}*")
    st.progress(score / 5)
    strength_msg = ["very weak", "weak", "moderate", "strong", "very strong", "excellent"]
    st.subheader(f"strength level: {strength_msg[score]}")
    if suggestions:
        st.write("Suggestions to improve your password:")
        for s in suggestions:
            st.write(f"- {s}")
            