from flask import Flask, request, jsonify
import openai
import stripe
import json
import os
import random
import string
from typing import List, Dict
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Add CORS headers manually
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
    response.headers.add('Access-Control-Allow-Methods', 'GET,POST,OPTIONS')
    return response

# Configuration - Initialize OpenAI client
client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
stripe.api_key = os.getenv('STRIPE_SECRET_KEY')
STRIPE_WEBHOOK_SECRET = os.getenv('STRIPE_WEBHOOK_SECRET')

# In-memory conversation history
conversations = {}

# Simulated user database with saved payment methods (Etsy pattern)
# In production: Use PostgreSQL/MongoDB
USERS_DB = {
    "demo_user": {
        "email": "demo@example.com",
        "name": "Demo User",
        "saved_payment_methods": [
            {
                "id": "pm_card_visa",  # Stripe test token
                "type": "card",
                "card": {
                    "brand": "visa",
                    "last4": "4242",
                    "exp_month": 12,
                    "exp_year": 2025
                },
                "is_default": True
            },
            {
                "id": "pm_card_mastercard",
                "type": "card",
                "card": {
                    "brand": "mastercard",
                    "last4": "4444",
                    "exp_month": 6,
                    "exp_year": 2026
                },
                "is_default": False
            }
        ]
    }
}

# Sample product catalog
PRODUCTS = {
    "gift_card_25": {
        "name": "$25 Gift Card",
        "price": 2500,
        "currency": "usd",
        "description": "Perfect starter gift"
    },
    "gift_card_50": {
        "name": "$50 Gift Card",
        "price": 5000,
        "currency": "usd",
        "description": "Most popular choice"
    },
    "gift_card_100": {
        "name": "$100 Gift Card",
        "price": 10000,
        "currency": "usd",
        "description": "Premium gift option"
    }
}

# Define available functions for ChatGPT (Etsy pattern)
tools = [
    {
        "type": "function",
        "function": {
            "name": "list_products",
            "description": "Get list of available products for sale",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_saved_payment_methods",
            "description": "Get user's saved payment methods from their account",
            "parameters": {
                "type": "object",
                "properties": {
                    "user_id": {
                        "type": "string",
                        "description": "User ID (automatically provided)"
                    }
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "process_payment_with_saved_method",
            "description": "Process payment using a saved payment method (like Etsy does)",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_id": {
                        "type": "string",
                        "description": "The product ID to purchase"
                    },
                    "payment_method_id": {
                        "type": "string",
                        "description": "ID of the saved payment method to use"
                    }
                },
                "required": ["product_id", "payment_method_id"]
            }
        }
    }
]

def list_products() -> str:
    """Return list of available products"""
    products_info = []
    for pid, product in PRODUCTS.items():
        products_info.append({
            "id": pid,
            "name": product["name"],
            "price": f"${product['price']/100:.2f}",
            "description": product["description"]
        })
    return json.dumps(products_info)

def generate_gift_card_code():
    """Generate a random gift card code"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=16))

def get_saved_payment_methods(user_id: str = "demo_user") -> str:
    """Get user's saved payment methods (Etsy pattern)"""
    
    user = USERS_DB.get(user_id)
    if not user:
        return json.dumps({"error": "User not found"})
    
    methods = []
    for pm in user["saved_payment_methods"]:
        methods.append({
            "id": pm["id"],
            "brand": pm["card"]["brand"],
            "last4": pm["card"]["last4"],
            "display": f"{pm['card']['brand'].upper()} ending in {pm['card']['last4']}",
            "is_default": pm.get("is_default", False)
        })
    
    print(f"✅ Retrieved {len(methods)} saved payment methods for user: {user_id}")
    
    return json.dumps({
        "success": True,
        "payment_methods": methods,
        "user_name": user["name"]
    })

def process_payment_with_saved_method(product_id: str, payment_method_id: str, 
                                     user_id: str = "demo_user") -> str:
    """Process payment using saved payment method (Etsy-like pattern)"""
    
    user = USERS_DB.get(user_id)
    if not user:
        return json.dumps({"error": "User not found"})
    
    product = PRODUCTS.get(product_id)
    if not product:
        return json.dumps({"error": "Product not found"})
    
    # Find the payment method
    payment_method = None
    for pm in user["saved_payment_methods"]:
        if pm["id"] == payment_method_id:
            payment_method = pm
            break
    
    if not payment_method:
        return json.dumps({"error": "Payment method not found"})
    
    try:
        print(f"🤖 Processing payment with saved method: {payment_method['card']['brand']} {payment_method['card']['last4']}")
        
        # Create payment intent with saved payment method (Etsy pattern)
        payment_intent = stripe.PaymentIntent.create(
            amount=product['price'],
            currency=product['currency'],
            payment_method=payment_method_id,
            confirm=True,
            automatic_payment_methods={
                'enabled': True,
                'allow_redirects': 'never'
            },
            receipt_email=user['email'],
            metadata={
                'user_id': user_id,
                'product_id': product_id,
                'product_name': product['name']
            }
        )
        
        print(f"✅ Payment Intent: {payment_intent.id} - Status: {payment_intent.status}")
        
        if payment_intent.status == 'succeeded':
            # Generate gift card code
            gift_card_code = generate_gift_card_code()
            
            return json.dumps({
                "success": True,
                "payment_id": payment_intent.id,
                "amount": payment_intent.amount / 100,
                "currency": payment_intent.currency.upper(),
                "product_name": product['name'],
                "gift_card_code": gift_card_code,
                "payment_method_used": f"{payment_method['card']['brand'].upper()} ending in {payment_method['card']['last4']}",
                "message": f"✅ Payment successful using {payment_method['card']['brand'].upper()} ending in {payment_method['card']['last4']}"
            })
        else:
            return json.dumps({
                "success": False,
                "status": payment_intent.status,
                "message": "Payment requires additional action"
            })
            
    except stripe.error.CardError as e:
        print(f"❌ Card Error: {str(e)}")
        return json.dumps({
            "error": True,
            "message": f"Payment failed: {e.user_message or str(e)}"
        })
    except stripe.error.StripeError as e:
        print(f"❌ Stripe Error: {str(e)}")
        return json.dumps({
            "error": True,
            "message": f"Payment error: {str(e)}"
        })
    except Exception as e:
        print(f"❌ General Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return json.dumps({
            "error": True,
            "message": str(e)
        })

def execute_function(function_name: str, arguments: Dict, user_id: str = "demo_user") -> str:
    """Execute the requested function"""
    if function_name == "list_products":
        return list_products()
    elif function_name == "get_saved_payment_methods":
        return get_saved_payment_methods(user_id)
    elif function_name == "process_payment_with_saved_method":
        return process_payment_with_saved_method(
            arguments.get("product_id"),
            arguments.get("payment_method_id"),
            user_id
        )
    else:
        return json.dumps({"error": "Unknown function"})

@app.route('/chat', methods=['POST'])
def chat():
    """Main chat endpoint - Etsy Pattern"""
    data = request.json
    user_message = data.get('message', '')
    session_id = data.get('session_id', 'default')
    
    # Simulate logged-in user (in production: use real auth/OAuth)
    user_id = "demo_user"
    user_name = USERS_DB[user_id]["name"]
    
    # Initialize conversation history
    if session_id not in conversations:
        conversations[session_id] = [
            {
                "role": "system",
                "content": f"""You are an autonomous AI shopping agent using the PRODUCTION PATTERN (Etsy-like).

IMPORTANT CONTEXT:
- User is logged in as: {user_name}
- User ID: {user_id}
- User has saved payment methods in their account
- NEVER ask for card numbers - user already has cards saved!

YOUR WORKFLOW (Etsy Pattern):
1. **Browse Phase**: Help user find products using list_products()
2. **Purchase Intent Detection**: When user wants to buy, immediately call get_saved_payment_methods()
3. **Present Options**: Show their saved cards and ask which to use
4. **Confirm & Process**: Call process_payment_with_saved_method() with their chosen card
5. **Deliver**: Show gift card code and receipt

CRITICAL RULES:
- NEVER ask for card numbers, expiry, or CVC
- User has saved payment methods - use them!
- Be conversational but efficient
- Automatically fetch saved methods when user wants to buy

EXAMPLE CONVERSATION:
User: "I want the $50 gift card"
You: [Call get_saved_payment_methods()]
You: "I can charge your VISA ending in 4242 (default) or your MASTERCARD ending in 4444. Which would you prefer?"
User: "Use the Visa"
You: [Call process_payment_with_saved_method() with pm_card_visa]
You: "✅ Done! Charged $50.00 to your Visa 4242. Your gift card code is: ABCD1234EFGH5678"

This is how Etsy, Instacart, and other platforms do agentic commerce - secure and user-friendly!"""
            }
        ]
    
    # Add user message
    conversations[session_id].append({
        "role": "user",
        "content": user_message
    })
    
    try:
        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=conversations[session_id],
            tools=tools,
            tool_choice="auto"
        )
        
        assistant_message = response.choices[0].message
        
        # Check if function call is needed
        if assistant_message.tool_calls:
            # Add assistant's function call to history
            conversations[session_id].append({
                "role": "assistant",
                "content": assistant_message.content,
                "tool_calls": assistant_message.tool_calls
            })
            
            gift_card_data = None
            
            # Execute each function call
            for tool_call in assistant_message.tool_calls:
                function_name = tool_call.function.name
                arguments = json.loads(tool_call.function.arguments)
                
                print(f"🔧 Agent executing: {function_name}")
                print(f"📝 Arguments: {arguments}")
                
                # Execute function with user context
                function_response = execute_function(function_name, arguments, user_id)
                print(f"📤 Function response: {function_response}")
                
                # Check for gift card code
                try:
                    response_data = json.loads(function_response)
                    if response_data.get("gift_card_code"):
                        gift_card_data = response_data
                except:
                    pass
                
                # Add function result to conversation
                conversations[session_id].append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": function_response
                })
            
            # Get final response from ChatGPT
            final_response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=conversations[session_id]
            )
            
            final_message = final_response.choices[0].message.content
            conversations[session_id].append({
                "role": "assistant",
                "content": final_message
            })
            
            print(f"💬 Agent response: {final_message}")
            
            return jsonify({
                "response": final_message,
                "session_id": session_id,
                "gift_card_data": gift_card_data,
                "pattern": "etsy_production"
            })
        else:
            # No function call, just return response
            conversations[session_id].append({
                "role": "assistant",
                "content": assistant_message.content
            })
            
            return jsonify({
                "response": assistant_message.content,
                "session_id": session_id,
                "pattern": "etsy_production"
            })
            
    except Exception as e:
        print(f"❌ Error in chat endpoint: {str(e)}")
        return jsonify({"error": str(e)}), 500

@app.route('/webhook', methods=['POST'])
def webhook():
    """Handle Stripe webhooks"""
    payload = request.data
    sig_header = request.headers.get('Stripe-Signature')
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, STRIPE_WEBHOOK_SECRET
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 400
    
    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        print(f"✅ Webhook: Payment confirmed for session {session['id']}")
        
    return jsonify({"status": "success"}), 200

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "mode": "etsy_production_pattern",
        "pattern": "saved_payment_methods"
    })

@app.route('/user/payment-methods', methods=['GET'])
def get_user_payment_methods():
    """API endpoint to view saved payment methods"""
    user_id = "demo_user"
    result = get_saved_payment_methods(user_id)
    return jsonify(json.loads(result))

if __name__ == '__main__':
    # Validate API keys before starting
    if not os.getenv('OPENAI_API_KEY'):
        print("❌ ERROR: OPENAI_API_KEY not found")
        exit(1)
    
    if not os.getenv('STRIPE_SECRET_KEY'):
        print("❌ ERROR: STRIPE_SECRET_KEY not found")
        exit(1)
    
    print("✅ OpenAI API Key loaded")
    print("✅ Stripe API Key loaded")
    print(f"✅ Stripe Key: {stripe.api_key[:12]}...")
    
    if stripe.api_key.startswith('sk_test_'):
        print("✅ Stripe in TEST MODE")
    elif stripe.api_key.startswith('sk_live_'):
        print("⚠️  WARNING: Stripe in LIVE MODE")
    
    print("\n" + "="*60)
    print("🏪 ETSY PRODUCTION PATTERN ACTIVATED")
    print("="*60)
    print("✅ Uses saved payment methods (no card collection)")
    print("✅ More secure - PCI compliant pattern")
    print("✅ Better UX - one-click purchases")
    print("✅ Production-ready architecture")
    print("\nDemo User has these saved cards:")
    print("  • VISA ending in 4242 (default)")
    print("  • MASTERCARD ending in 4444")
    print("="*60 + "\n")
    
    app.run(debug=True, port=5000)