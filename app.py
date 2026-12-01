import streamlit as st
import joblib
import re

model = joblib.load("economic_news_classifier.pkl")

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

st.title("US Economic News Classifier")

st.write(
    "Enter a news article or economic news statement "
    "to predict whether it is relevant economic news."
)

news_text = st.text_area(
    "Enter News Text",
    height=200,
    placeholder="Example: The economy is growing rapidly with lower unemployment."
)

if st.button("Predict"):
    if news_text.strip() == "":
        st.warning("Please enter some news text...")
    else:
        cleaned_text = clean_text(news_text)

        prediction = model.predict([cleaned_text])

        if prediction[0] == 1:
            st.success("✅ Relevant Economic News")
        else:
            st.error("❌ Not Relevant Economic News")