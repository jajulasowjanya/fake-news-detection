import pickle
import streamlit as st

st.set_page_config(page_title="Fake News Detector", page_icon="📰")

@st.cache_resource
def load():
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)
    with open("vectorizer.pkl", "rb") as f:
        vec = pickle.load(f)
    return model, vec

model, vectorizer = load()

st.title("📰 Fake News Detection")
text = st.text_area("Paste a news article or headline:", height=250)

if st.button("Check"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        X = vectorizer.transform([text])
        pred = model.predict(X)[0]
        proba = model.predict_proba(X)[0]
        if pred == 1:
            st.success(f"✅ Likely REAL ({proba[1]:.1%} confidence)")
        else:
            st.error(f"🚨 Likely FAKE ({proba[0]:.1%} confidence)")