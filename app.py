#!/usr/bin/env python3
"""
Flask API for NLP Program
Provides REST endpoints for text analysis
"""

from flask import Flask, request, jsonify
from nlp_program import NLPProcessor

app = Flask(__name__)
processor = NLPProcessor()


@app.route('/')
def home():
    """Home endpoint with API documentation"""
    return jsonify({
        "name": "NLP Program API",
        "version": "1.0",
        "description": "A comprehensive Natural Language Processing toolkit",
        "endpoints": {
            "/": "API documentation (this page)",
            "/analyze": "POST - Analyze text with comprehensive NLP features",
            "/sentiment": "POST - Analyze sentiment of text",
            "/keywords": "POST - Extract keywords from text",
            "/entities": "POST - Extract entities from text",
            "/statistics": "POST - Get text statistics",
            "/health": "GET - Health check endpoint"
        },
        "usage": {
            "example": {
                "url": "/analyze",
                "method": "POST",
                "body": {
                    "text": "Your text to analyze here"
                }
            }
        }
    })


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "NLP API"})


@app.route('/analyze', methods=['POST'])
def analyze():
    """Comprehensive text analysis endpoint"""
    if not request.json or 'text' not in request.json:
        return jsonify({"error": "Missing 'text' field in request body"}), 400

    text = request.json['text']

    if not text or not isinstance(text, str):
        return jsonify({"error": "Text must be a non-empty string"}), 400

    try:
        # Get all analysis components
        stats = processor.get_text_statistics(text)
        sentiment = processor.sentiment_analysis(text)
        keywords = processor.extract_keywords(text, top_n=5)
        entities = processor.extract_entities(text)
        tokens = processor.tokenize(text)
        filtered_tokens = processor.remove_stopwords(tokens)
        word_freq = processor.get_word_frequency(filtered_tokens, top_n=10)

        return jsonify({
            "success": True,
            "analysis": {
                "statistics": stats,
                "sentiment": sentiment,
                "keywords": keywords,
                "entities": entities,
                "word_frequency": [{"word": word, "count": count} for word, count in word_freq]
            }
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/sentiment', methods=['POST'])
def sentiment():
    """Sentiment analysis endpoint"""
    if not request.json or 'text' not in request.json:
        return jsonify({"error": "Missing 'text' field in request body"}), 400

    text = request.json['text']

    if not text or not isinstance(text, str):
        return jsonify({"error": "Text must be a non-empty string"}), 400

    try:
        result = processor.sentiment_analysis(text)
        return jsonify({"success": True, "sentiment": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/keywords', methods=['POST'])
def keywords():
    """Keyword extraction endpoint"""
    if not request.json or 'text' not in request.json:
        return jsonify({"error": "Missing 'text' field in request body"}), 400

    text = request.json['text']
    top_n = request.json.get('top_n', 5)

    if not text or not isinstance(text, str):
        return jsonify({"error": "Text must be a non-empty string"}), 400

    try:
        result = processor.extract_keywords(text, top_n=top_n)
        return jsonify({"success": True, "keywords": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/entities', methods=['POST'])
def entities():
    """Entity extraction endpoint"""
    if not request.json or 'text' not in request.json:
        return jsonify({"error": "Missing 'text' field in request body"}), 400

    text = request.json['text']

    if not text or not isinstance(text, str):
        return jsonify({"error": "Text must be a non-empty string"}), 400

    try:
        result = processor.extract_entities(text)
        return jsonify({"success": True, "entities": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/statistics', methods=['POST'])
def statistics():
    """Text statistics endpoint"""
    if not request.json or 'text' not in request.json:
        return jsonify({"error": "Missing 'text' field in request body"}), 400

    text = request.json['text']

    if not text or not isinstance(text, str):
        return jsonify({"error": "Text must be a non-empty string"}), 400

    try:
        result = processor.get_text_statistics(text)
        return jsonify({"success": True, "statistics": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# For local development
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
