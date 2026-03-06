# Personal Finance AI Agent with Encrypted Storage

A secure personal finance assistant that analyzes spending patterns using AI and stores sensitive data with SQLCipher encryption.

## Features
- Encrypted SQLite database using SQLCipher
- Flask API for managing transactions
- OpenAI-powered spending analysis
- Budget recommendations based on spending patterns

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Set your OpenAI API key: `export OPENAI_API_KEY=your_key_here`
3. Run the app: `python app.py`
4. Visit http://localhost:5000 to use the API

## API Endpoints
- `POST /transaction` - Add a new transaction
- `GET /transactions` - Get all transactions
- `GET /analysis` - Get AI spending analysis

## Example Usage
bash
# Add a transaction
curl -X POST http://localhost:5000/transaction \
  -H "Content-Type: application/json" \
  -d '{"amount": 25.50, "category": "food", "description": "Lunch at cafe"}'

# Get analysis
curl http://localhost:5000/analysis
