import openai
import os
import json
from collections import defaultdict
from datetime import datetime

class AIAnalyzer:
    """AI-powered financial analysis using OpenAI API"""
    
    def __init__(self):
        """Initialize OpenAI client"""
        openai.api_key = os.getenv('OPENAI_API_KEY')
        if not openai.api_key:
            print("Warning: OPENAI_API_KEY not set. Set it as environment variable.")
    
    def analyze_spending(self, transactions):
        """Analyze spending patterns and provide AI-powered insights"""
        if not openai.api_key:
            return self._fallback_analysis(transactions)
        
        try:
            # Prepare transaction summary for AI
            summary = self._prepare_transaction_summary(transactions)
            
            # Create AI prompt for analysis
            prompt = f"""
            Analyze the following personal finance data and provide insights:
            
            {summary}
            
            Please provide:
            1. Top spending categories
            2. Spending patterns and trends
            3. Budget recommendations
            4. Money-saving suggestions
            
            Keep the response concise and actionable.
            """
            
            # Call OpenAI API
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful personal finance advisor."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500
            )
            
            ai_insights = response.choices[0].message.content
            
            return {
                "ai_insights": ai_insights,
                "summary": summary,
                "total_spent": sum(t['amount'] for t in transactions)
            }
            
        except Exception as e:
            print(f"AI Analysis error: {e}")
            return self._fallback_analysis(transactions)
    
    def _prepare_transaction_summary(self, transactions):
        """Prepare transaction data for AI analysis"""
        # Group by category
        category_totals = defaultdict(float)
        for transaction in transactions:
            category_totals[transaction['category']] += transaction['amount']
        
        total_spent = sum(category_totals.values())
        
        summary = f"Total Transactions: {len(transactions)}\n"
        summary += f"Total Amount Spent: ${total_spent:.2f}\n\n"
        summary += "Spending by Category:\n"
        
        for category, amount in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
            percentage = (amount / total_spent) * 100 if total_spent > 0 else 0
            summary += f"- {category.title()}: ${amount:.2f} ({percentage:.1f}%)\n"
        
        return summary
    
    def _fallback_analysis(self, transactions):
        """Provide basic analysis when OpenAI API is not available"""
        if not transactions:
            return {"message": "No transactions to analyze"}
        
        # Calculate basic statistics
        category_totals = defaultdict(float)
        for transaction in transactions:
            category_totals[transaction['category']] += transaction['amount']
        
        total_spent = sum(category_totals.values())
        avg_transaction = total_spent / len(transactions)
        top_category = max(category_totals.items(), key=lambda x: x[1])
        
        return {
            "basic_analysis": {
                "total_spent": f"${total_spent:.2f}",
                "average_transaction": f"${avg_transaction:.2f}",
                "transaction_count": len(transactions),
                "top_category": f"{top_category[0]} (${top_category[1]:.2f})",
                "categories": dict(category_totals)
            },
            "note": "Set OPENAI_API_KEY for AI-powered insights"
        }