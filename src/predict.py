def predict_sentiment(model, vectorizer, text, preprocess_function):

    text = preprocess_function(text)

    vector = vectorizer.transform([text])

    prediction = model.predict(vector)

    if prediction[0] == 1:
        return "Positive Review"

    return "Negative Review"
