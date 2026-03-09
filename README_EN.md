# Random Prompt Art Gallery

An experimental project exploring the boundaries of AI art creation. The system automatically generates meaningless random phrases (e.g., "the crying sound of purple squares"), uses DALL-E API to generate corresponding images, and allows users to rate these "intentionless creations".

## Getting Started

### Prerequisites
- Python 3.8+
- OpenAI API Key (DALL-E access)

### Installation

1. Clone or copy the project directory

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure API Key:
```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your DALL-E API Key
# DALL_E_API_KEY=sk-your_actual_api_key_here
```

4. Run the application:
```bash
uvicorn main:app --reload
```

5. Open your browser and navigate to `http://localhost:8000`

## Project Goal

This project aims to study:

1. Human aesthetic judgment of AI-generated meaningless images
2. The necessity of "intention" in AI art creation
3. The relationship between randomness and artistic value

## Technology Stack

- **Backend**: FastAPI, Uvicorn
- **Frontend**: Jinja2 templates, HTML/CSS/JavaScript
- **AI API**: OpenAI DALL-E API
- **Data Storage**: CSV files, JSON files

## Installation

1. Clone or copy the project directory

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file based on `.env.example`:
```env
DALL_E_API_KEY=your_api_key_here
```

4. Run the application:
```bash
uvicorn main:app --reload
```

5. Open your browser and navigate to `http://localhost:8000`

## Usage

1. Click "Generate Random Art" to create a random prompt and generate an image
2. View the generated image with its prompt
3. Rate the artwork using the slider (1-5 stars)
4. Submit your evaluation
5. Browse the gallery to see all generated artworks and their ratings

## Project Structure

```
random-prompt-gallery/
├── main.py                 # FastAPI application
├── generate_prompt.py      # Random prompt generator
├── generate_image.py       # DALL-E API image generator
├── evaluate.py             # Evaluation data storage
├── requirements.txt        # Python dependencies
├── .env.example           # Environment template
├── templates/             # Jinja2 templates
│   ├── index.html         # Main page
│   ├── gallery.html       # Gallery page
│   └── stats.html         # Statistics page
├── static/                # Static assets
│   ├── script.js          # Frontend JavaScript
│   └── style.css          # CSS styles
└── data/                  # Data storage
    ├── evaluations.csv    # User ratings
    └── prompts.json       # Prompt history
```

## API Endpoints

- `GET /api/v1/generate` - Generate a random prompt with image
- `POST /api/v1/evaluate` - Submit a rating for a prompt/image
- `GET /api/v1/stats` - Get evaluation statistics
- `GET /` - Main page (index)
- `GET /gallery` - Gallery page

## Configuration

See `CONFIG.md` for detailed configuration instructions.

## Docker Deployment

### Prerequisites
- Docker installed on your system
- Docker Compose installed (optional but recommended)

### Using Docker Compose (Recommended)

1. Create `.env` file with your API Key:
```bash
cp .env.example .env
# Edit .env with your DALL-E API Key
```

2. Build and start the container:
```bash
docker-compose up -d
```

3. Access the application at http://localhost:8000

### Using Docker Directly

1. Build the image:
```bash
docker build -t random-prompt-gallery .
```

2. Run the container:
```bash
docker run -p 8000:8000 -v $(pwd)/data:/app/data -v $(pwd)/.env:/app/.env random-prompt-gallery
```

3. Access the application at http://localhost:8000

## Architecture

```
┌────────────────────────────────────────────────────────────┐
│                   FastAPI Application                      │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   /api/v1   │  │  /gallery   │  │   /stats    │         │
│  │  /generate  │  │   /gallery  │  │   /stats    │         │
│  └──────┬──────┘  └─────────────┘  └─────────────┘         │
│         │                                                   │
│  ┌──────┴──────┐                                            │
│  │   Main App  │                                            │
│  │  (routing)  │                                            │
│  └──────┬──────┘                                            │
└─────────┼───────────────────────────────────────────────────┘
          │
    ┌─────┴─────┐
    │  Jinja2   │
    │ Templates │
    └─────┬─────┘
          │
    ┌─────┴─────┐
    │   Static  │
    │  (CSS/JS) │
    └───────────┘

Backend Modules:
  - generate_prompt.py  → Random phrase generation
  - generate_image.py   → DALL-E API integration
  - evaluate.py         → Rating & data persistence
```

## Acknowledgements

This project uses the OpenAI DALL-E API to generate artwork from text prompts.

- **API Provider**: OpenAI
- **DALL-E API Docs**: https://platform.openai.com/docs/guides/images

## License

MIT License

---

## Support the Author

If you find this project helpful, feel free to buy me a coffee! ☕

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| Chain | Address |
|-------|---------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
