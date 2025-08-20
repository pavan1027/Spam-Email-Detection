import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import streamlit as st
import os

# Spam Email Detection App
# ---------------------------------------------
# 1. Place your dataset as 'mail_data.csv' in the same folder as this script.
#    The CSV should have columns: 'Category' (ham/spam), 'Message' (email text)
#    Example:
#    Category,Message
#    ham,Hello, how are you?
#    spam,Win money now!!!
#
# 2. Install required packages:
#    pip install pandas scikit-learn streamlit
#
# 3. Run the app:
#    streamlit run spam_detection_app.py
# ---------------------------------------------

# Load data
DATA_PATH = os.path.join(os.path.dirname(__file__), 'mail_data.csv')
if not os.path.exists(DATA_PATH):
    st.error("Dataset 'mail_data.csv' not found. Please add it to the project folder.")
    st.stop()

try:
    data = pd.read_csv(DATA_PATH)
except Exception as e:
    st.error(f"Error loading CSV: {e}")
    st.stop()

if 'Category' not in data.columns or 'Message' not in data.columns:
    st.error("CSV must have 'Category' and 'Message' columns.")
    st.stop()

# Preprocess
clean_data = data.drop_duplicates()
clean_data['Category'] = clean_data['Category'].replace(['ham', 'spam'], ['Not Spam', 'Spam'])

# Split data
X = clean_data['Message']
y = clean_data['Category']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Feature extraction
vectorizer = CountVectorizer(stop_words='english')
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Train model
model = MultinomialNB()
model.fit(X_train_vec, y_train)

# Accuracy
accuracy = model.score(X_test_vec, y_test)

# Prediction function
def predict_spam(message):
    input_vec = vectorizer.transform([message])
    result = model.predict(input_vec)
    return result[0]

# Streamlit UI
st.title('Spam Email Detection')

st.sidebar.header("Model Information")
st.sidebar.write(f"Accuracy: {accuracy*100:.2f}%")
st.sidebar.write(f"Trained on {len(clean_data)} messages")

input_message = st.text_input('Enter an email/message to check:')

if st.button('Validate'):
    if input_message.strip():
        prediction = predict_spam(input_message)
        if prediction == 'Spam':
            st.error(f"Result: {prediction}")
        else:
            st.success(f"Result: {prediction}")
    else:
        st.warning("Please enter a valid message.")
