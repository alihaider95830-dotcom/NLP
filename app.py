#!/usr/bin/env python3
"""
NLP Flask Web Application
A modern web interface for Natural Language Processing
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import re
import string
from collections import Counter
from typing import List, Dict, Tuple
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for API requests

# Configure Flask
app.config['JSON_SORT_KEYS'] = False
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max request size


class NLPProcessor:
    """Enhanced NLP processing class with various text analysis capabilities"""

    def __init__(self):
        """Initialize the NLP processor"""
        self.stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
            'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
            'should', 'could', 'may', 'might', 'must', 'can', 'this', 'that',
            'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they',
            'what', 'which', 'who', 'when', 'where', 'why', 'how'
        }

        # Enhanced sentiment lexicon
        self.positive_words = {
            'good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic',
            'awesome', 'brilliant', 'perfect', 'love', 'best', 'happy',
            'beautiful', 'nice', 'pleasant', 'delightful', 'superb', 'outstanding',
            'magnificent', 'marvelous', 'spectacular', 'fabulous', 'incredible',
            'exceptional', 'splendid', 'terrific', 'glorious', 'phenomenal',
            'impressive', 'remarkable', 'lovely', 'enjoyable', 'positive'
        }

        self.negative_words = {
            'bad', 'terrible', 'awful', 'horrible', 'poor', 'worst', 'hate',
            'sad', 'ugly', 'unpleasant', 'disappointing', 'dreadful', 'lousy',
            'inferior', 'pathetic', 'disgusting', 'annoying', 'frustrating',
            'useless', 'worthless', 'miserable', 'nasty', 'offensive', 'appalling',
            'atrocious', 'abysmal', 'dire', 'dismal', 'negative', 'unfortunate'
        }

    def clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        if not text:
            return ""
        text = text.lower()
        text = ' '.join(text.split())
        return text

    def tokenize(self, text: str) -> List[str]:
        """Tokenize text into words"""
        text = self.clean_text(text)
        text = re.sub(r'[^\w\s]', ' ', text)
        tokens = text.split()
        return tokens

    def remove_stopwords(self, tokens: List[str]) -> List[str]:
        """Remove common stop words from token list"""
        return [token for token in tokens if token not in self.stop_words]

    def get_word_frequency(self, tokens: List[str], top_n: int = 10) -> List[Tuple[str, int]]:
        """Get most common words and their frequencies"""
        counter = Counter(tokens)
        return counter.most_common(top_n)

    def sentiment_analysis(self, text: str) -> Dict[str, any]:
        """Analyze sentiment of text using lexicon-based approach"""
        if not text or not text.strip():
            return {
                "sentiment": "neutral",
                "score": 0.0,
                "positive_words": 0,
                "negative_words": 0,
                "confidence": 0.0
            }

        tokens = self.tokenize(text)
        if not tokens:
            return {
                "sentiment": "neutral",
                "score": 0.0,
                "positive_words": 0,
                "negative_words": 0,
                "confidence": 0.0
            }

        positive_count = sum(1 for token in tokens if token in self.positive_words)
        negative_count = sum(1 for token in tokens if token in self.negative_words)

        total_sentiment_words = positive_count + negative_count

        if total_sentiment_words == 0:
            sentiment = "neutral"
            score = 0.0
            confidence = 0.0
        else:
            score = (positive_count - negative_count) / len(tokens)
            confidence = total_sentiment_words / len(tokens)

            if score > 0.05:
                sentiment = "positive"
            elif score < -0.05:
                sentiment = "negative"
            else:
                sentiment = "neutral"

        return {
            "sentiment": sentiment,
            "score": round(score, 3),
            "positive_words": positive_count,
            "negative_words": negative_count,
            "confidence": round(confidence, 3)
        }

    def extract_entities(self, text: str) -> Dict[str, List[str]]:
        """Enhanced entity extraction"""
        entities = {
            "proper_nouns": [],
            "emails": [],
            "urls": [],
            "hashtags": [],
            "mentions": []
        }

        if not text:
            return entities

        # Extract emails
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        entities["emails"] = re.findall(email_pattern, text)

        # Extract URLs
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        entities["urls"] = re.findall(url_pattern, text)

        # Extract hashtags
        hashtag_pattern = r'#\w+'
        entities["hashtags"] = re.findall(hashtag_pattern, text)

        # Extract mentions
        mention_pattern = r'@\w+'
        entities["mentions"] = re.findall(mention_pattern, text)

        # Extract capitalized words (potential proper nouns)
        words = text.split()
        for word in words:
            clean_word = word.strip(string.punctuation)
            if clean_word and len(clean_word) > 1 and clean_word[0].isupper():
                if clean_word not in entities["proper_nouns"] and not clean_word.startswith(('@', '#')):
                    entities["proper_nouns"].append(clean_word)

        return entities

    def get_text_statistics(self, text: str) -> Dict[str, any]:
        """Get comprehensive statistics about the text"""
        if not text:
            return {
                "character_count": 0,
                "word_count": 0,
                "sentence_count": 0,
                "paragraph_count": 0,
                "avg_word_length": 0,
                "avg_sentence_length": 0,
                "unique_words": 0,
                "lexical_diversity": 0
            }

        tokens = self.tokenize(text)
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        paragraphs = [p.strip() for p in text.split('\n') if p.strip()]

        unique_words = len(set(tokens))
        lexical_diversity = unique_words / len(tokens) if tokens else 0

        return {
            "character_count": len(text),
            "word_count": len(tokens),
            "sentence_count": len(sentences),
            "paragraph_count": len(paragraphs),
            "avg_word_length": round(sum(len(token) for token in tokens) / len(tokens), 2) if tokens else 0,
            "avg_sentence_length": round(len(tokens) / len(sentences), 2) if sentences else 0,
            "unique_words": unique_words,
            "lexical_diversity": round(lexical_diversity, 3)
        }

    def extract_keywords(self, text: str, top_n: int = 10) -> List[Dict[str, any]]:
        """Extract important keywords with scores"""
        if not text:
            return []

        tokens = self.tokenize(text)
        filtered_tokens = self.remove_stopwords(tokens)
        word_freq = self.get_word_frequency(filtered_tokens, top_n)

        # Calculate TF scores
        max_freq = word_freq[0][1] if word_freq else 1
        keywords = [
            {
                "word": word,
                "count": count,
                "score": round(count / max_freq, 3)
            }
            for word, count in word_freq
        ]

        return keywords

    def analyze_text(self, text: str) -> Dict:
        """Comprehensive text analysis with enhanced features"""
        if not text or not text.strip():
            return {
                "error": "Empty text provided",
                "statistics": self.get_text_statistics(""),
                "sentiment": self.sentiment_analysis(""),
                "keywords": [],
                "entities": self.extract_entities(""),
                "word_frequency": []
            }

        try:
            stats = self.get_text_statistics(text)
            sentiment = self.sentiment_analysis(text)
            keywords = self.extract_keywords(text, top_n=10)
            entities = self.extract_entities(text)

            tokens = self.tokenize(text)
            filtered_tokens = self.remove_stopwords(tokens)
            word_freq = self.get_word_frequency(filtered_tokens, top_n=15)

            return {
                "statistics": stats,
                "sentiment": sentiment,
                "keywords": keywords,
                "entities": entities,
                "word_frequency": [{"word": w, "count": c} for w, c in word_freq]
            }
        except Exception as e:
            return {
                "error": str(e),
                "statistics": {},
                "sentiment": {},
                "keywords": [],
                "entities": {},
                "word_frequency": []
            }


# Initialize NLP processor
processor = NLPProcessor()


@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')


@app.route('/api/analyze', methods=['POST'])
def analyze():
    """API endpoint for text analysis"""
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "No data provided"}), 400

        text = data.get('text', '')

        if not text or not text.strip():
            return jsonify({"error": "Please provide text to analyze"}), 400

        if len(text) > 50000:
            return jsonify({"error": "Text too long. Maximum 50,000 characters allowed"}), 400

        results = processor.analyze_text(text)

        if "error" in results and results.get("statistics", {}).get("word_count", 0) == 0:
            return jsonify({"error": results["error"]}), 400

        return jsonify(results), 200

    except Exception as e:
        return jsonify({"error": f"Analysis failed: {str(e)}"}), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "NLP Analysis API"}), 200


@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def server_error(e):
    """Handle 500 errors"""
    return jsonify({"error": "Internal server error"}), 500


# For Vercel serverless deployment
app_handler = app


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug)
