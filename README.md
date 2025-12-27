# NLP Logs Hybrid Classifier

A hybrid log classification system that combines rule-based regex, BERT embeddings, unsupervised clustering, supervised ML, and LLMs to classify system and application logs efficiently and scalably. This project is designed to balance determinism, semantic understanding, and flexibility, making it suitable for real-world log analysis pipelines.

## Key Features

* Regex-based classification for high-confidence, deterministic log patterns
* BERT embeddings for semantic understanding of unstructured logs
* DBSCAN clustering to group similar logs without predefined labels
* Supervised classifiers (Logistic Regression / Naive Bayes) for learned patterns
* LLM-based fallback classification for complex or ambiguous logs
* FastAPI service for CSV-based batch classification

## Classification Strategy (Hybrid Approach)

Logs are processed using the following priority order:

1. Regex rules

    * Handles predictable events (e.g. backups, uploads, logins)
    * Fast and deterministic

2. BERT + Supervised ML

    * Used when regex does not match
    * Learns semantic patterns from labeled data

3. LLM-based classification

    * Used as a fallback for complex, security-related, or rare logs
    * Produces human-readable semantic labels

This hybrid approach avoids over-reliance on any single technique

## How It Works

1. Upload a CSV file containing:

    * source
    * log_message

2. Each log entry is processed as follows:

    * Regex classification attempt
    * If unresolved → BERT-based classifier
    * If still unresolved → LLM-based classifier

3. A new column classified_label is added

4. The classified CSV is returned as output

## Running the fastAPI server
* Install dependencies
```pip install -r requirements.txt```

* Start the FastAPI server
```uvicorn server:app --reload```

* Endpoint
```POST /classify/```
