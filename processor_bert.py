from sentence_transformers import SentenceTransformer
import joblib

transformer_model = SentenceTransformer('all-MiniLM-L6-v2')
clf = joblib.load('models/log_classifier.joblib')

def classify_with_bert(log_message):
    log_embedding = transformer_model.encode(log_message)
    probabilities = clf.predict_proba([log_embedding])[0]
    if max(probabilities) < 0.5:
        return "Unclassified"
    return clf.predict([log_embedding])[0]
