# SMS Spam Detector (Live App)

**[Try the live app](https://veera-spam-detector.streamlit.app/)**

A web app that checks whether an SMS message looks like spam, built with Streamlit and scikit-learn.

## How it works
- Text is converted to word counts (Bag of Words)
- A Naive Bayes model predicts spam or ham
- The app shows the prediction with a confidence bar

## Model performance
- Accuracy 98.7%, spam recall 92% (full analysis in the [training project](https://github.com/Veerakabilan31/sms-spam-classifier))

## Limitations
- Counts words and cannot understand meaning, so friendly-sounding spam can slip through
- Confidence percentages are overconfident (a known Naive Bayes trait)

## Run locally
pip install -r requirements.txt
streamlit run app.py

## Tools
Python, scikit-learn, Streamlit, joblib
