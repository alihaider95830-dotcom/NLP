#!/usr/bin/env python3
"""
NLP Flask Application - Web interface for Natural Language Processing
Features: Text preprocessing, sentiment analysis, NER, and more
"""

from flask import Flask, render_template, request, jsonify
from nlp_program import NLPProcessor

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Initialize NLP processor
processor = NLPProcessor()


@app.route('/')
def index():
    """Main page with text input form"""
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    """Analyze text and return results"""
    if request.method == 'POST':
        # Get text from form or JSON
        if request.is_json:
            data = request.get_json()
            text = data.get('text', '')
        else:
            text = request.form.get('text', '')

        if not text or not text.strip():
            return render_template('index.html', error="Please enter some text to analyze")

        # Get analysis results
        stats = processor.get_text_statistics(text)
        sentiment = processor.sentiment_analysis(text)
        keywords = processor.extract_keywords(text, top_n=10)
        entities = processor.extract_entities(text)

        # Get word frequency
        tokens = processor.tokenize(text)
        filtered_tokens = processor.remove_stopwords(tokens)
        word_freq = processor.get_word_frequency(filtered_tokens, top_n=15)

        results = {
            'text': text,
            'statistics': stats,
            'sentiment': sentiment,
            'keywords': keywords,
            'entities': entities,
            'word_frequency': word_freq
        }

        return render_template('results.html', results=results)


@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """API endpoint for text analysis (returns JSON)"""
    if not request.is_json:
        return jsonify({'error': 'Content-Type must be application/json'}), 400

    data = request.get_json()
    text = data.get('text', '')

    if not text or not text.strip():
        return jsonify({'error': 'Text is required'}), 400

    # Get analysis results
    stats = processor.get_text_statistics(text)
    sentiment = processor.sentiment_analysis(text)
    keywords = processor.extract_keywords(text, top_n=10)
    entities = processor.extract_entities(text)

    # Get word frequency
    tokens = processor.tokenize(text)
    filtered_tokens = processor.remove_stopwords(tokens)
    word_freq = processor.get_word_frequency(filtered_tokens, top_n=15)

    results = {
        'statistics': stats,
        'sentiment': sentiment,
        'keywords': keywords,
        'entities': entities,
        'word_frequency': [{'word': word, 'count': count} for word, count in word_freq]
    }

    return jsonify(results)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
