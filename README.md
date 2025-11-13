# NLP Text Analyzer

A modern, full-featured Natural Language Processing web application built with Flask. Analyze text for sentiment, extract keywords, identify entities, and get comprehensive text statistics through a beautiful web interface or RESTful API.

## Features

### Web Application
- **Modern UI**: Responsive, beautiful interface with smooth animations
- **Real-time Analysis**: Instant text analysis with visual results
- **Interactive Dashboard**: Multiple analysis views with charts and visualizations
- **Example Texts**: Quick-start examples for different use cases

### NLP Capabilities
- **Text Statistics**: Word count, character count, sentence analysis, lexical diversity, and more
- **Sentiment Analysis**: Determine if text is positive, negative, or neutral with confidence scores
- **Keyword Extraction**: Automatically identify the most important words with TF scoring
- **Entity Recognition**: Extract emails, URLs, hashtags, mentions, and proper nouns
- **Word Frequency Analysis**: Visualize the most common words with interactive charts
- **RESTful API**: Use the analysis engine in your own applications

## Live Demo

Deploy to Vercel and access your application at your Vercel URL!

## Quick Start

### Local Development

1. Clone the repository:
```bash
git clone <your-repo-url>
cd NLP
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the web application:
```bash
python app.py
```

4. Open your browser and navigate to `http://localhost:5000`

### Run with Flask Development Server

```bash
export FLASK_ENV=development
flask run
```

### Use the CLI Tool

You can also use the standalone CLI tool:

```bash
# Interactive mode
python nlp_program.py

# Analyze specific text
python nlp_program.py "Your text to analyze here"
```

## Deploy to Vercel

### Option 1: Deploy via Vercel CLI

1. Install Vercel CLI:
```bash
npm install -g vercel
```

2. Login to Vercel:
```bash
vercel login
```

3. Deploy:
```bash
vercel
```

4. Follow the prompts and your app will be deployed!

### Option 2: Deploy via Vercel Dashboard

1. Push your code to GitHub
2. Go to [vercel.com](https://vercel.com)
3. Click "New Project"
4. Import your GitHub repository
5. Vercel will automatically detect the configuration
6. Click "Deploy"

Your app will be live in seconds!

### Vercel Configuration

The project includes a `vercel.json` file that automatically configures:
- Python runtime
- Flask application routing
- Production environment variables

No additional configuration needed!

## API Documentation

### Analyze Text

**Endpoint**: `POST /api/analyze`

**Request Body**:
```json
{
  "text": "Your text to analyze here"
}
```

**Response**:
```json
{
  "statistics": {
    "character_count": 100,
    "word_count": 20,
    "sentence_count": 2,
    "paragraph_count": 1,
    "avg_word_length": 5.5,
    "avg_sentence_length": 10,
    "unique_words": 18,
    "lexical_diversity": 0.9
  },
  "sentiment": {
    "sentiment": "positive",
    "score": 0.15,
    "positive_words": 3,
    "negative_words": 0,
    "confidence": 0.15
  },
  "keywords": [
    {
      "word": "example",
      "count": 5,
      "score": 1.0
    }
  ],
  "entities": {
    "proper_nouns": ["Python", "Flask"],
    "emails": ["user@example.com"],
    "urls": ["https://example.com"],
    "hashtags": ["#nlp"],
    "mentions": ["@user"]
  },
  "word_frequency": [
    {
      "word": "example",
      "count": 5
    }
  ]
}
```

**Example using curl**:
```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "This is amazing! I love Natural Language Processing."}'
```

**Example using Python**:
```python
import requests

response = requests.post(
    'http://localhost:5000/api/analyze',
    json={'text': 'This is amazing! I love Natural Language Processing.'}
)

results = response.json()
print(f"Sentiment: {results['sentiment']['sentiment']}")
```

### Health Check

**Endpoint**: `GET /api/health`

**Response**:
```json
{
  "status": "healthy",
  "service": "NLP Analysis API"
}
```

## Project Structure

```
NLP/
├── app.py                 # Main Flask web application
├── nlp_program.py         # Standalone CLI NLP processor
├── templates/
│   └── index.html        # Frontend UI with embedded CSS/JS
├── requirements.txt       # Python dependencies
├── vercel.json           # Vercel deployment configuration
├── .vercelignore         # Files to exclude from deployment
└── README.md             # This file
```

## Technology Stack

- **Backend**: Flask 3.0+ (Python 3.7+)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Deployment**: Vercel (Serverless Functions)
- **NLP**: Custom implementation using Python standard library
- **CORS**: Flask-CORS for cross-origin requests
- **Production Server**: Gunicorn

## Features in Detail

### Text Statistics
- Character and word counting
- Sentence and paragraph analysis
- Average word and sentence length
- Unique word count
- Lexical diversity calculation (vocabulary richness)

### Sentiment Analysis
- Enhanced lexicon-based sentiment detection
- Confidence scoring based on sentiment word density
- Positive/negative word counting
- Support for neutral sentiment
- Visual sentiment indicators

### Entity Recognition
- Email address extraction with regex validation
- URL detection (http/https)
- Hashtag identification (#tag)
- Mention extraction (@username)
- Proper noun detection (capitalized words)

### Keyword Extraction
- Advanced stop word filtering
- Frequency-based ranking
- TF (Term Frequency) scoring
- Configurable top-N results

### Word Frequency Visualization
- Interactive bar charts
- Top 15 most common words
- Animated transitions
- Proportional scaling

## Environment Variables

- `PORT`: Server port (default: 5000)
- `FLASK_ENV`: Environment mode (development/production)
- `MAX_CONTENT_LENGTH`: Maximum request size (default: 16MB)

## Limits

- Maximum text length: 50,000 characters
- Maximum request size: 16MB
- Response timeout: 10 minutes (Vercel serverless limit)

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Development

### Running Tests

```bash
# Install dev dependencies (if added in future)
pip install -r requirements-dev.txt

# Run tests
python -m pytest
```

### Local Development Tips

1. Enable debug mode:
```bash
export FLASK_ENV=development
python app.py
```

2. Watch for file changes (Flask auto-reloads in debug mode)

3. Test API endpoints:
```bash
# Health check
curl http://localhost:5000/api/health

# Analyze text
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "Test text here"}'
```

## Troubleshooting

### Port Already in Use
```bash
# Find and kill process using port 5000
lsof -ti:5000 | xargs kill -9

# Or use a different port
PORT=8000 python app.py
```

### Vercel Deployment Issues
- Ensure `vercel.json` is in the root directory
- Check that `requirements.txt` includes all dependencies
- Verify Python version compatibility (3.7+)
- Check Vercel deployment logs for errors

### CORS Errors
The app includes Flask-CORS for cross-origin requests. If you still encounter CORS issues:
- Verify flask-cors is installed
- Check browser console for specific CORS errors
- Ensure API endpoints return proper CORS headers

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### How to Contribute
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Roadmap

- [ ] Add support for multiple languages
- [ ] Integrate advanced NLP libraries (spaCy, transformers)
- [ ] Add text summarization
- [ ] Implement named entity recognition (NER)
- [ ] Add export functionality (PDF, JSON, CSV)
- [ ] User authentication and saved analyses
- [ ] Rate limiting and API key management
- [ ] Batch processing support

## License

MIT License - Feel free to use this project for any purpose.

## Author

Built with ❤️ using Flask and modern web technologies

## Acknowledgments

- Flask framework and community
- Vercel for serverless deployment
- Python standard library contributors

## Support

For issues or questions:
- Open an issue on GitHub
- Check existing issues for solutions
- Review the API documentation above

---

**Made with Python 🐍 | Powered by Flask 🌶️ | Deployed on Vercel ▲**
