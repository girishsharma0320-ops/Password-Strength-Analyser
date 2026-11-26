
import streamlit as st
import re

st.set_page_config(
    page_title="Password Strength Analyser",
    page_icon="🔐",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: white;
}
h1 {color: #45D6A5;}
div[data-testid="stMetric"] {
    background-color: #1c293b;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("🔐 Password Strength Analyser")
st.write("Cybersecurity Project | Password Security Dashboard")
st.divider()

st.subheader("🔍 Check Your Password")

password = st.text_input(
    "Enter password",
    type="password",
    placeholder="Enter your password here"
)

if st.button("Analyse Password", type="primary"):

    if not password:
        st.warning("Please enter a password.")

    else:
        checks = {
            "Minimum 8 characters": len(password) >= 8,
            "Uppercase letters": bool(re.search(r"[A-Z]", password)),
            "Lowercase letters": bool(re.search(r"[a-z]", password)),
            "Numbers": bool(re.search(r"[0-9]", password)),
            "Special characters": bool(re.search(r"[^a-zA-Z0-9]", password)),
            "Minimum 12 characters": len(password) >= 12
        }

        common_passwords = [
            "password", "123456", "12345678",
            "qwerty", "admin", "password123"
        ]

        score = sum(checks.values())

        if password.lower() in common_passwords:
            score = 0

        if score <= 2:
            strength = "WEAK"
            message = "Your password needs improvement."
        elif score <= 4:
            strength = "MEDIUM"
            message = "Your password is moderately secure."
        else:
            strength = "STRONG"
            message = "Good! Your password passes most checks."

        st.divider()
        st.subheader("📊 Analysis Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Security Score", f"{score}/6")
        col2.metric("Password Length", len(password))
        col3.metric("Strength", strength)

        st.progress(score / 6)

        st.info(message)

        st.subheader("✅ Security Checklist")

        for name, passed in checks.items():
            if passed:
                st.success("✓ " + name)
            else:
                st.error("✗ " + name)

        st.subheader("💡 Recommendations")

        if len(password) < 12:
            st.write("- Use at least 12 characters.")

        if not checks["Uppercase letters"]:
            st.write("- Add uppercase letters.")

        if not checks["Lowercase letters"]:
            st.write("- Add lowercase letters.")

        if not checks["Numbers"]:
            st.write("- Include numbers.")

        if not checks["Special characters"]:
            st.write("- Include special characters.")

        if password.lower() in common_passwords:
            st.warning("Avoid common passwords.")

        st.caption("Your password is not saved by this dashboard.")

st.divider()

st.subheader("🛡️ About the Project")

st.write("""
The Password Strength Analyser is a cybersecurity project
developed using Python.

It helps users evaluate passwords based on:
- Password length
- Uppercase and lowercase letters
- Numbers
- Special characters
- Basic common-password detection
""")

st.caption("Developed as a Cybersecurity Project")

