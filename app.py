from flask import Flask, request, jsonify
import os
from datetime import datetime
from database import Database
from ai_analyzer import AIAnalyzer

app = Flask(__name__)

# Initialize database and AI analyzer
db = Database()
ai_analyzer = AIAnalyzer()

@app.route('/')
def home():
    """Simple home page with API documentation"""
    return {
        "message": "Personal Finance AI Agent API",
        "endpoints": {
            "POST /transaction": "Add new transaction",
            "GET /transactions": "Get all transactions", 
            "GET /analysis": "Get AI spending analysis"
        },
        "example": {
            "add_transaction": {
                "amount": 25.50,
                "category": "food",
                "description": "Lunch at cafe"
            }
        }
    }

@app.route('/transaction', methods=['POST'])
def add_transaction():
    """Add a new financial transaction to encrypted database"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not all(key in data for key in ['amount', 'category', 'description']):
            return jsonify({"error": "Missing required fields: amount, category, description"}), 400
        
        # Add transaction to encrypted database
        transaction_id = db.add_transaction(
            amount=float(data['amount']),
            category=data['category'],
            description=data['description']
        )
        
        return jsonify({
            "message": "Transaction added successfully",
            "transaction_id": transaction_id
        }), 201
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/transactions', methods=['GET'])
def get_transactions():
    """Retrieve all transactions from encrypted database"""
    try:
        transactions = db.get_all_transactions()
        return jsonify({
            "transactions": transactions,
            "count": len(transactions)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/analysis', methods=['GET'])
def get_analysis():
    """Get AI-powered spending analysis and budget recommendations"""
    try:
        # Get transactions from database
        transactions = db.get_all_transactions()
        
        if not transactions:
            return jsonify({"message": "No transactions found. Add some transactions first!"})
        
        # Get AI analysis
        analysis = ai_analyzer.analyze_spending(transactions)
        
        return jsonify({
            "analysis": analysis,
            "transaction_count": len(transactions)
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("Starting Personal Finance AI Agent...")
    print("Make sure to set your OPENAI_API_KEY environment variable!")
    app.run(debug=True, port=5000)