"""Train and test the Scam Sentinel text model (optional, the web page does not need this)."""
import re
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report

df = pd.read_csv("messages.csv")  # columns: text, label (1 = fraud, 0 = safe), type


def clean(t):
    t = t.lower()
    t = re.sub(r"https?://\S+|www\.\S+", " urltoken ", t)
    t = re.sub(r"\d[\d,.]*", " numtoken ", t)
    return t


X_tr, X_te, y_tr, y_te = train_test_split(
    df.text.map(clean), df.label, test_size=0.25, stratify=df.label, random_state=42
)

model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2), stop_words="english")),
    ("clf", MultinomialNB(alpha=0.5)),
])
model.fit(X_tr, y_tr)
print(classification_report(y_te, model.predict(X_te), target_names=["safe", "fraud"]))
joblib.dump(model, "fraud_model.joblib")

tests = [
    "Sir this is the bank. Your account is blocked. Share the OTP right now or we will freeze it today.",
    "Hi Ravi, here are the notes from today's design review. I will send the mockups by Thursday.",
]
for t in tests:
    print(f"{model.predict_proba([clean(t)])[0][1]:.0%} fraud risk -> {t[:60]}...")
