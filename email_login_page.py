import streamlit as st

# Login validation function
def validate_login(email, password):
    """
    Basic function to validate login credentials.
    Replace this with a database or authentication service in production.
    """
    valid_email = "user@example.com"
    valid_password = "password123"
    return email == valid_email and password == valid_password

# Streamlit App
def main():
    # Page title
    st.title("Email Login Page")

    # Email input
    email = st.text_input("Enter your email", placeholder="example@example.com")

    # Password input
    password = st.text_input("Enter your password", type="password")

    # Login button
    if st.button("Login"):
        if validate_login(email, password):
            st.success("Login successful!")
        else:
            st.error("Invalid email or password. Please try again.")

if __name__ == "__main__":
    main()
