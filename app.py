# app.py
import streamlit as st
import secrets
import string

def generate_password(length: int) -> str:
    """Generate a strong password with at least one of each required type."""
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase          # यहाँ underscore था, अब सही
    digits = string.digits
    symbols = string.punctuation
    all_chars = lowercase + uppercase + digits + symbols   # underscore लगाया

    # Guarantee at least one of each type
    password_parts = [                           # underscore लगाया
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(symbols),
    ]

    # Fill remaining positions
    for _ in range(length - 4):
        password_parts.append(secrets.choice(all_chars))

    # Shuffle securely
    rng = secrets.SystemRandom()
    rng.shuffle(password_parts)

    return ''.join(password_parts)

# ------------------ Web UI ------------------
st.set_page_config(page_title="Strong Password Generator", page_icon="🔐")
st.title("🔐 Strong Password Generator")
st.markdown("Generate a cryptographically secure password with letters, numbers, and symbols.")

length = st.number_input(
    "Enter password length (minimum 4):",
    min_value=4,
    max_value=100,
    value=12,
    step=1
)

if st.button("⚡ Generate Password"):
    password = generate_password(int(length))
    st.success("✅ Your strong password is ready!")
    st.code(password, language="text")
    st.info("💡 This password is generated in your browser session (server-side). We do not store or log any password.")
else:
    st.info("👆 Click the button above to generate a password.")

st.markdown("---")
st.caption("Made with Python + Streamlit | Uses secrets module for cryptographically strong randomness.")
