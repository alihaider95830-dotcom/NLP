# NLP Text Analysis - Flask Web Application

A comprehensive Natural Language Processing toolkit built with Python and Flask. This application provides both a modern web interface and a command-line tool for powerful text analysis capabilities.

## Features

- **Text Preprocessing**: Tokenization, cleaning, and stop word removal
- **Sentiment Analysis**: Lexicon-based sentiment detection (positive, negative, neutral)
- **Entity Extraction**: Identifies proper nouns, emails, and URLs
- **Text Statistics**: Character count, word count, sentence count, and more
- **Keyword Extraction**: Identifies the most important words in the text
- **Word Frequency Analysis**: Shows the most common words

## Requirements

- Python 3.7 or higher
- Flask 3.0+ (for web application)

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Web Application (Recommended)

1. Start the Flask development server:

```bash
python app.py
```

2. Open your browser and navigate to `http://localhost:5000`
3. Enter your text in the form and click "Analyze Text"
4. View comprehensive analysis results including statistics, sentiment, keywords, and more

The web interface provides:
- Beautiful, responsive design
- Visual representation of word frequencies
- Easy-to-read sentiment badges
- Entity highlighting
- API endpoint for programmatic access

### Command Line with Custom Text

```bash
python nlp_program.py "Your text to analyze goes here"
```

### Interactive Mode

Simply run the program without arguments:

```bash
python nlp_program.py
```

The program will:
1. Show a demo analysis with sample text
2. Enter interactive mode where you can input text to analyze
3. Type 'quit' or 'q' to exit

### Example

```bash
python nlp_program.py "Natural Language Processing is amazing! It helps computers understand human language."
```

### REST API Endpoint

The Flask application also provides a JSON API endpoint for programmatic access:

```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "Your text to analyze here"}'
```

**Response format:**
```json
{
  "statistics": { ... },
  "sentiment": { ... },
  "keywords": [ ... ],
  "entities": { ... },
  "word_frequency": [ ... ]
}
```

### Output

The program provides:
- 📊 Text Statistics (word count, character count, etc.)
- 😊 Sentiment Analysis (positive/negative/neutral with score)
- 🔑 Keywords (most important words)
- 🏷️ Entities (proper nouns, emails, URLs)
- 📈 Word Frequency (most common words)

## Project Structure

```
NLP/
├── app.py                  # Flask web application
├── nlp_program.py          # Core NLP processor class & CLI tool
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── templates/             # HTML templates
│   ├── base.html         # Base layout
│   ├── index.html        # Home page with input form
│   └── results.html      # Analysis results page
└── static/               # Static files
    └── style.css         # CSS styling
```

## Code Example

```python
from nlp_program import NLPProcessor

# Initialize processor
processor = NLPProcessor()

# Analyze text
text = "This is a great example of NLP!"
results = processor.analyze_text(text)

# Get specific analysis
sentiment = processor.sentiment_analysis(text)
print(f"Sentiment: {sentiment['sentiment']}")

# Extract keywords
keywords = processor.extract_keywords(text)
print(f"Keywords: {keywords}")
```

## Features in Detail

### Text Statistics
- Character count
- Word count
- Sentence count
- Average word length
- Unique word count

### Sentiment Analysis
Uses a lexicon-based approach to determine if text is:
- Positive (score > 0.05)
- Negative (score < -0.05)
- Neutral (score between -0.05 and 0.05)

### Entity Extraction
- **Proper Nouns**: Capitalized words (names, places, etc.)
- **Emails**: Valid email addresses
- **URLs**: Web links

### Keyword Extraction
Removes common stop words and identifies the most frequent meaningful terms.

## Example Output

```
============================================================
NLP TEXT ANALYSIS
============================================================

📊 TEXT STATISTICS:
  Character Count: 234
  Word Count: 45
  Sentence Count: 3
  Avg Word Length: 5.2
  Unique Words: 32

😊 SENTIMENT ANALYSIS:
  Sentiment: POSITIVE
  Score: 0.044
  Positive words: 3
  Negative words: 1

🔑 KEYWORDS:
  language, processing, natural, computers, technology

🏷️ ENTITIES:
  Proper Nouns: Natural, Language, Processing
  Emails: demo@example.com

📈 TOP WORDS (excluding stop words):
  language: 3
  processing: 2
  natural: 2
  computers: 1
  technology: 1
============================================================
```

## Extending the Program

The program is designed to be easily extended. You can:
- Add more sentiment words to the lexicons
- Improve entity recognition with regex patterns
- Add custom stop words
- Implement additional analysis features

## Production Deployment

For production deployment, consider:

1. Set `debug=False` in `app.py`
2. Use a production WSGI server like Gunicorn:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```
3. Use Nginx as a reverse proxy
4. Set proper security headers
5. Use environment variables for configuration

## License

MIT License - Feel free to use and modify as needed.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.
