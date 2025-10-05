from textblob import TextBlob
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    confidence = None

    if request.method == 'POST':
        text = request.form['text']
        blob = TextBlob(text)
        sentiment_value = blob.sentiment.polarity
        confidence = round(abs(sentiment_value), 2)

        if sentiment_value > 0:
            result = "😊 Positive"
        elif sentiment_value < 0:
            result = "😔 Negative"
        else:
            result = "😐 Neutral"

    return render_template('index.html', result=result, confidence=confidence)

if __name__ == '__main__':
    app.run(debug=True)
