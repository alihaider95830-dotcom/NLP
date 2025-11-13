#!/usr/bin/env python3
"""
NLP Program - A comprehensive Natural Language Processing toolkit
Features: Text preprocessing, sentiment analysis, NER, and more
"""

import re
import string
from collections import Counter
from typing import List, Dict, Tuple
import sys


class NLPProcessor:
    """Main NLP processing class with various text analysis capabilities"""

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

        # Simple sentiment lexicon
        self.positive_words = {
            'good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic',
            'awesome', 'brilliant', 'perfect', 'love', 'best', 'happy',
            'beautiful', 'nice', 'pleasant', 'delightful', 'superb', 'outstanding'
        }

        self.negative_words = {
            'bad', 'terrible', 'awful', 'horrible', 'poor', 'worst', 'hate',
            'sad', 'ugly', 'unpleasant', 'disappointing', 'dreadful', 'lousy',
            'inferior', 'pathetic', 'disgusting', 'annoying', 'frustrating'
        }

    def clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        # Convert to lowercase
        text = text.lower()
        # Remove extra whitespace
        text = ' '.join(text.split())
        return text

    def tokenize(self, text: str) -> List[str]:
        """Tokenize text into words"""
        # Remove punctuation and split into words
        text = self.clean_text(text)
        # Keep only alphanumeric characters and spaces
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
        tokens = self.tokenize(text)

        positive_count = sum(1 for token in tokens if token in self.positive_words)
        negative_count = sum(1 for token in tokens if token in self.negative_words)

        total_sentiment_words = positive_count + negative_count

        if total_sentiment_words == 0:
            sentiment = "neutral"
            score = 0.0
        else:
            score = (positive_count - negative_count) / len(tokens) if len(tokens) > 0 else 0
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
            "negative_words": negative_count
        }

    def extract_entities(self, text: str) -> Dict[str, List[str]]:
        """Simple entity extraction (capitalized words, emails, URLs)"""
        entities = {
            "proper_nouns": [],
            "emails": [],
            "urls": []
        }

        # Extract emails
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        entities["emails"] = re.findall(email_pattern, text)

        # Extract URLs
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        entities["urls"] = re.findall(url_pattern, text)

        # Extract capitalized words (potential proper nouns)
        words = text.split()
        for word in words:
            # Remove punctuation
            clean_word = word.strip(string.punctuation)
            if clean_word and clean_word[0].isupper() and len(clean_word) > 1:
                if clean_word not in entities["proper_nouns"]:
                    entities["proper_nouns"].append(clean_word)

        return entities

    def get_text_statistics(self, text: str) -> Dict[str, int]:
        """Get basic statistics about the text"""
        tokens = self.tokenize(text)
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]

        return {
            "character_count": len(text),
            "word_count": len(tokens),
            "sentence_count": len(sentences),
            "avg_word_length": round(sum(len(token) for token in tokens) / len(tokens), 2) if tokens else 0,
            "unique_words": len(set(tokens))
        }

    def extract_keywords(self, text: str, top_n: int = 5) -> List[str]:
        """Extract important keywords by removing stop words and finding frequent terms"""
        tokens = self.tokenize(text)
        filtered_tokens = self.remove_stopwords(tokens)
        word_freq = self.get_word_frequency(filtered_tokens, top_n)
        return [word for word, count in word_freq]

    def analyze_text(self, text: str) -> Dict:
        """Comprehensive text analysis"""
        print("\n" + "="*60)
        print("NLP TEXT ANALYSIS")
        print("="*60)

        # Statistics
        print("\n📊 TEXT STATISTICS:")
        stats = self.get_text_statistics(text)
        for key, value in stats.items():
            print(f"  {key.replace('_', ' ').title()}: {value}")

        # Sentiment Analysis
        print("\n😊 SENTIMENT ANALYSIS:")
        sentiment = self.sentiment_analysis(text)
        print(f"  Sentiment: {sentiment['sentiment'].upper()}")
        print(f"  Score: {sentiment['score']}")
        print(f"  Positive words: {sentiment['positive_words']}")
        print(f"  Negative words: {sentiment['negative_words']}")

        # Keywords
        print("\n🔑 KEYWORDS:")
        keywords = self.extract_keywords(text, top_n=5)
        print(f"  {', '.join(keywords)}")

        # Entities
        print("\n🏷️  ENTITIES:")
        entities = self.extract_entities(text)
        if entities["proper_nouns"]:
            print(f"  Proper Nouns: {', '.join(entities['proper_nouns'][:10])}")
        if entities["emails"]:
            print(f"  Emails: {', '.join(entities['emails'])}")
        if entities["urls"]:
            print(f"  URLs: {', '.join(entities['urls'])}")

        # Word Frequency
        print("\n📈 TOP WORDS (excluding stop words):")
        tokens = self.tokenize(text)
        filtered_tokens = self.remove_stopwords(tokens)
        word_freq = self.get_word_frequency(filtered_tokens, top_n=10)
        for word, count in word_freq:
            print(f"  {word}: {count}")

        print("\n" + "="*60 + "\n")

        return {
            "statistics": stats,
            "sentiment": sentiment,
            "keywords": keywords,
            "entities": entities,
            "word_frequency": word_freq
        }


def main():
    """Main function to run the NLP program"""
    print("Welcome to the NLP Program!")
    print("="*60)

    # Initialize processor
    processor = NLPProcessor()

    # Check if text is provided as argument
    if len(sys.argv) > 1:
        text = ' '.join(sys.argv[1:])
    else:
        # Demo text
        text = """
        Natural Language Processing is amazing! It allows computers to understand
        human language. This technology is used in many applications like chatbots,
        sentiment analysis, and machine translation. The field has grown significantly
        with the advent of deep learning. Companies like Google, Amazon, and Microsoft
        invest heavily in NLP research. Email me at demo@example.com for more info.
        Overall, it's a fantastic and exciting field to work in!
        """
        print("No input provided. Using demo text...\n")

    # Analyze the text
    results = processor.analyze_text(text)

    # Interactive mode (only if stdin is available)
    print("\n💡 TIP: Run with your own text using:")
    print("   python nlp_program.py \"Your text here\"")

    if sys.stdin.isatty():
        print("\nOr use interactive mode:")
        while True:
            try:
                user_input = input("\nEnter text to analyze (or 'quit' to exit): ").strip()
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("Thank you for using the NLP Program!")
                    break
                if user_input:
                    processor.analyze_text(user_input)
            except (EOFError, KeyboardInterrupt):
                print("\nThank you for using the NLP Program!")
                break


if __name__ == "__main__":
    main()
