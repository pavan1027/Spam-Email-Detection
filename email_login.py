import streamlit as st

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
    
def validate_login(email, password):
    """
    A basic function to validate login credentials.
    Replace this with a database check or authentication service.
    """
    # Hardcoded credentials for demonstration
    valid_email = "user@example.com"
    valid_password = "password123"
    
    return email == valid_email and password == valid_password

if __name__ == "__main__":
    main()
