import streamlit as st
import joblib
st.set_page_config(page_title="SMS Spam Detector", page_icon="📩")


@st.cache_resource

def load_model():
    return joblib.load("spam_model.joblib")

model= load_model()

st.title("📩 SMS Spam Detector")
st.write("Type or paste something....")

message=st.text_area("Your Message:",height=120)

if st.button("Check message"):
    if message.strip()=="":
        st.warning("Please type a message first")

    else:
        spam_prob= model.predict_proba([message])[0][1]
        if spam_prob>=0.5:
            st.error(f"🚨 SPAM ({spam_prob:.1%} sure)")

        else:
            st.success(f"✅ Normal message ({1-spam_prob:.1%} sure)")

        st.progress(float(spam_prob))
        st.caption("The bar shows the spam probablity")

st.caption("Model: Bag of words + Naive Bayes. It count words but cannot understand meaning. so casual-sounding spam can fool it")