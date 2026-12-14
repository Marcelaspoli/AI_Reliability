
import pandas as pd
from sklearn.metrics import classification_report, confusion_matrix

results = pd.read_csv("experiments/southstar_semantic.csv")
labels = pd.read_csv("data/human_labels.csv")

data = results.merge(labels, on="id")

print("Evaluator vs Human Labels")
print(classification_report(
    data["human_status"],
    data["status"],
    labels=["pass", "fail"],
    zero_division=0
))

print("Confusion Matrix")
print(confusion_matrix(
    data["human_status"],
    data["status"],
    labels=["pass", "fail"]
))
