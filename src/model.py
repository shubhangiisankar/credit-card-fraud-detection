from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

def logistic_model():
    return LogisticRegression()

def random_forest_model():
    return RandomForestClassifier(n_estimators=100, random_state=42)

def xgboost_model():
    return XGBClassifier(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=6,
        random_state=42
    )