import re
import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

fake = pd.read_csv("Fake.csv")
true = pd.read_csv("True.csv")
fake["label"] = 0   # 0 = Fake
true["label"] = 1   # 1 = Real

df = pd.concat([fake, true], ignore_index=True)

def clean(t):
    t = str(t)
    t = re.sub(r"^.{0,60}?\(Reuters\)\s*-\s*", "", t)
    t = re.sub(r"\(?Reuters\)?", "", t)
    return t

df["content"] = (df["title"].fillna("") + " " + df["text"].fillna("")).apply(clean)
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

X_train, X_test, y_train, y_test = train_test_split(
    df["content"], df["label"], test_size=0.2, random_state=42, stratify=df["label"]
)

vectorizer = TfidfVectorizer(stop_words="english", max_df=0.7, max_features=50000)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

model = LogisticRegression(max_iter=1000)
model.fit(X_train_vec, y_train)

pred = model.predict(X_test_vec)
print("Accuracy:", accuracy_score(y_test, pred))
print(classification_report(y_test, pred, target_names=["Fake", "Real"]))

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)
with open("vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)
print("Saved model.pkl and vectorizer.pkl")