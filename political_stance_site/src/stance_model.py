from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

# Using a reliable open-source stance detection model
MODEL_NAME = "cardiffnlp/twitter-roberta-base-stance-climate"  # Public and works fine

# Load model and tokenizer
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)

# Define stance labels
LABELS = ["AGAINST", "FAVOR", "NEUTRAL"]

def predict_stance(text: str):
    """
    Predicts stance (AGAINST, FAVOR, NEUTRAL) from text input.
    """
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)
    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.nn.functional.softmax(outputs.logits, dim=-1)[0]
        idx = torch.argmax(probs).item()
    
    return LABELS[idx], {LABELS[i]: float(probs[i]) for i in range(len(LABELS))}

# --- For direct testing ---
if __name__ == "__main__":
    test_texts = [
        "Narendra Modi is doing great work for the economy!",
        "Rahul Gandhi has failed to connect with people.",
        "Both leaders are doing their part for democracy."
    ]
    for text in test_texts:
        stance, conf = predict_stance(text)
        print(f"Text: {text}\nPredicted stance: {stance}\nConfidence: {conf}\n")
