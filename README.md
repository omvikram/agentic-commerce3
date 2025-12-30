# 🏪 Agentic Commerce - Production Pattern (Etsy-like)

> An AI-powered autonomous shopping system using **production-grade security patterns** - just like Etsy, Instacart, and other major platforms. The agent handles purchases through natural conversation using **saved payment methods**, eliminating card entry and providing a secure, one-click experience.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-purple.svg)](https://openai.com/)
[![Stripe](https://img.shields.io/badge/Stripe-Test_Mode-blueviolet.svg)](https://stripe.com/)
[![Pattern](https://img.shields.io/badge/Pattern-Etsy_Production-orange.svg)](https://etsy.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🎯 What Makes This Special?

This implementation uses the **same pattern as Etsy's ChatGPT integration** - the production-ready approach where:

- 🔐 **Saved Payment Methods** - Users have pre-stored cards (no card entry!)
- 🤖 **Autonomous Agent** - AI decides when and how to process payments
- ✅ **One-Click Purchase** - "Use your Visa 4242?" → Done!
- 🏆 **Production Security** - PCI compliant, secure tokenization
- ⚡ **Lightning Fast** - From intent to purchase in seconds

### The Etsy/Production Pattern

```
Traditional E-commerce          Educational Demo              Production Pattern (This!)
─────────────────────          ──────────────────            ────────────────────────
1. Browse catalog              1. Chat: "I want X"          1. Chat: "I want X"
2. Add to cart                 2. Agent: "Card number?"      2. Agent: "Use Visa 4242?"
3. Go to checkout              3. User: 4242...              3. User: "Yes"
4. Fill payment form           4. Agent: "Expiry?"           4. ✅ Done!
5. Enter card details          5. User: 12/2025              
6. Click "Pay Now"             6. Agent: "CVC?"              
7. Confirm purchase            7. User: 123                  
8. Wait for confirmation       8. ✅ Done!                   
                               
❌ 8 steps                     ⚠️ 8 steps (but conversational) ✅ 3 steps
❌ Multiple pages              ⚠️ Security concerns          ✅ Production-ready
❌ Form friction               ⚠️ Card in chat logs          ✅ PCI compliant
                               ✅ Good for learning          ✅ Like Etsy/Instacart
```

---

## ✨ Key Features

### 🏆 Production-Grade Implementation

- **Saved Payment Methods**: Users have pre-stored cards (like Etsy, Amazon, Uber)
- **No Card Collection**: Never asks for card numbers, expiry, or CVC
- **Stripe Test Tokens**: Uses `pm_card_visa`, `pm_card_mastercard` 
- **PCI Compliant Pattern**: Cards never enter the conversation
- **One-Click Checkout**: "Use your Visa?" → "Yes" → Done!

### 🤖 Intelligent Agent Behaviors

- **Intent Recognition**: Detects when user wants to purchase
- **Payment Method Discovery**: Automatically fetches user's saved cards
- **Choice Presentation**: Shows available payment methods clearly
- **Autonomous Processing**: Completes transaction with confirmation
- **Instant Fulfillment**: Generates and delivers gift card codes immediately

### 💡 Technical Excellence

- **GPT-4o-mini Integration**: Advanced function calling
- **Session Management**: Maintains conversation context
- **Stripe Payment Intents**: Modern payment processing
- **Demo User System**: Simulated authentication for testing
- **Gift Card Generation**: 16-character alphanumeric codes
- **Error Recovery**: Graceful handling of payment failures

### 🎨 User Experience

- **Natural Conversation**: Feels like talking to a human assistant
- **Success Modals**: Beautiful animated confirmations
- **Real-time Feedback**: Typing indicators and status updates
- **Mobile Responsive**: Works perfectly on all devices
- **Clear Payment Info**: Shows which card will be charged

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    USER (Logged In)                         │
│              "I want to buy a gift card"                    │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────────┐
│              FRONTEND (index.html)                          │
│  • Chat Interface           • Success Modals                │
│  • Message Display          • Gift Card Display             │
└────────────────────────┬────────────────────────────────────┘
                         │ POST /chat
                         ↓
┌─────────────────────────────────────────────────────────────┐
│             FLASK BACKEND (app.py)                          │
│                                                             │
│  User Context: "demo_user"                                  │
│  Saved Cards: [Visa 4242, Mastercard 4444]                 │
│                                                             │
│  Functions:                                                 │
│  • list_products()                                          │
│  • get_saved_payment_methods()  ← Key difference!          │
│  • process_payment_with_saved_method()                      │
└────────┬────────────────────────────┬───────────────────────┘
         │                            │
         ↓                            ↓
┌──────────────────┐        ┌──────────────────┐
│   OpenAI API     │        │   Stripe API     │
│   (ChatGPT)      │        │                  │
│                  │        │ Uses pre-stored  │
│ Decides to fetch │        │ payment tokens   │
│ saved cards      │        │ (pm_card_visa)   │
└──────────────────┘        └──────────────────┘
```

### The Production Pattern Flow

```
1. User: "I want the $50 gift card"
   ↓
2. ChatGPT: Detects purchase intent
   ↓
3. ChatGPT: Calls get_saved_payment_methods()
   ↓
4. Backend: Returns ["Visa 4242 (default)", "Mastercard 4444"]
   ↓
5. Agent: "I can charge your Visa 4242 (default) or Mastercard 4444. Which?"
   ↓
6. User: "Use the Visa"
   ↓
7. ChatGPT: Calls process_payment_with_saved_method(
      product_id="gift_card_50",
      payment_method_id="pm_card_visa"
   )
   ↓
8. Backend: Creates Payment Intent with saved token
   ↓
9. Stripe: Processes payment (no card data sent!)
   ↓
10. Backend: Generates gift card code: "XNFK8H2M9PL4QR5T"
    ↓
11. Agent: "✅ Charged $50 to Visa 4242. Your code: XNFK8H2M9PL4QR5T"
    ↓
12. Frontend: Shows success modal with gift card
```

**Key Difference from Demo Pattern:**  
❌ No "What's your card number?"  
✅ Instead: "Use your Visa 4242?"

---

## 📋 Prerequisites

- **Python 3.8+** installed
- **pip** package manager
- **OpenAI API account** with credits
- **Stripe account** (test mode)
- **Modern web browser**

---

## 🚀 Quick Start

### 1. Installation

```bash
# Create project directory
mkdir agentic-commerce-etsy
cd agentic-commerce-etsy

# Install dependencies
pip install flask openai stripe python-dotenv
```

### 2. Get API Keys

**OpenAI API Key:**
1. Visit [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Create new key → Copy (starts with `sk-proj-`)

**Stripe Test Key:**
1. Visit [https://dashboard.stripe.com/test/apikeys](https://dashboard.stripe.com/test/apikeys)
2. Ensure **Test Mode** is ON
3. Copy **Secret key** (starts with `sk_test_`)

### 3. Configure Environment

Create `.env` file:

```bash
OPENAI_API_KEY=sk-proj-your-openai-api-key-here
STRIPE_SECRET_KEY=sk_test_your-stripe-test-key-here
STRIPE_WEBHOOK_SECRET=whsec_dummy_for_testing
```

### 4. Run the Application

```bash
python app.py
```

**Expected Output:**
```
✅ OpenAI API Key loaded
✅ Stripe API Key loaded
✅ Stripe Key: sk_test_51...
✅ Stripe in TEST MODE

============================================================
🏪 ETSY PRODUCTION PATTERN ACTIVATED
============================================================
✅ Uses saved payment methods (no card collection)
✅ More secure - PCI compliant pattern
✅ Better UX - one-click purchases
✅ Production-ready architecture

Demo User has these saved cards:
  • VISA ending in 4242 (default)
  • MASTERCARD ending in 4444
============================================================

 * Running on http://127.0.0.1:5000
```

### 5. Open Frontend

```bash
# Open index.html in browser
open index.html      # macOS
start index.html     # Windows
xdg-open index.html  # Linux
```

---

## 💬 Example Conversations

### Conversation 1: Quick Purchase (Default Card)

```
👤 You: Hi!

🤖 Agent: Hello! I'm your shopping assistant. I can help you purchase 
         gift cards using your saved payment methods. What would you 
         like today?

👤 You: I want the $50 gift card

🤖 Agent: Perfect! I can charge your VISA ending in 4242 (your default) 
         or your MASTERCARD ending in 4444. Which would you prefer?

👤 You: Use the Visa

🤖 Agent: Excellent choice! Processing your order...
         
         ✅ Payment successful! 
         Charged $50.00 to your Visa ending in 4242
         
         Your gift card code is: XNFK8H2M9PL4QR5T
         Payment ID: pi_3AbCdEf123456789
         
         Your gift card is ready to use immediately!

[Beautiful success modal appears with animated checkmark]
```

### Conversation 2: Express Purchase

```
👤 You: Buy me a $25 gift card

🤖 Agent: Sure! I'll use your default Visa ending in 4242. One moment...
         
         ✅ Done! 
         Charged $25.00 to your Visa 4242
         Gift card code: ABCD1234EFGH5678
```

### Conversation 3: Choosing Different Card

```
👤 You: I want the $100 gift card

🤖 Agent: I can charge your:
         • VISA ending in 4242 (default) 
         • MASTERCARD ending in 4444
         Which one would you like to use?

👤 You: The Mastercard please

🤖 Agent: Processing with your Mastercard ending in 4444...
         
         ✅ Payment complete!
         Charged $100.00 to your Mastercard 4444
         Gift card code: WXYZ5678ABCD1234
         Payment ID: pi_3XyZ789abc123
```

### Conversation 4: Browse First

```
👤 You: What gift cards do you offer?

🤖 Agent: We have three digital gift cards available:
         
         • $25 Gift Card - $25.00
           Perfect starter gift
           
         • $50 Gift Card - $50.00
           Most popular choice
           
         • $100 Gift Card - $100.00
           Premium gift option
         
         All cards are delivered instantly and never expire!
         Which one interests you?

👤 You: I'll take the most popular one

🤖 Agent: Great! That's our $50 Gift Card. I can charge your Visa 4242 
         or Mastercard 4444. Which would you prefer?

👤 You: Visa

🤖 Agent: ✅ Done! Code: MNOP9012QRST3456
```

---

## 🔐 Demo User Setup

Your application includes a pre-configured demo user:

```python
User Profile:
├── Name: "Demo User"
├── Email: "demo@example.com"
└── Saved Payment Methods:
    ├── VISA ending in 4242 (default) → pm_card_visa
    └── MASTERCARD ending in 4444 → pm_card_mastercard
```

**Both are Stripe test tokens** that always succeed. No real cards involved!

### View Saved Payment Methods

Visit: `http://localhost:5000/user/payment-methods`

**Response:**
```json
{
  "success": true,
  "payment_methods": [
    {
      "id": "pm_card_visa",
      "brand": "visa",
      "last4": "4242",
      "display": "VISA ending in 4242",
      "is_default": true
    },
    {
      "id": "pm_card_mastercard",
      "brand": "mastercard",
      "last4": "4444",
      "display": "MASTERCARD ending in 4444",
      "is_default": false
    }
  ],
  "user_name": "Demo User"
}
```

---

## 🆚 Pattern Comparison

### This Implementation vs Other Patterns

| Feature | Educational Demo | **Production (This!)** | Traditional |
|---------|-----------------|------------------------|-------------|
| **Card Collection** | In chat | Pre-saved | Form entry |
| **Security** | Demo only | Production-grade | Good |
| **Steps to Purchase** | 8 steps | **3 steps** | 8 steps |
| **User Trust** | Lower | **High** | Medium |
| **Speed** | Slow | **Fast** | Slow |
| **PCI Compliance** | ❌ No | **✅ Yes** | ✅ Yes |
| **Real-world Usage** | Learning | **Etsy/Instacart** | Amazon |
| **Card in Logs** | ⚠️ Yes | **✅ No** | ✅ No |
| **Agentic** | ✅ Yes | **✅ Yes** | ❌ No |

### Why This Pattern is Better

**Educational Demo Pattern:**
```
Agent: "What's your card number?"
User: "4242424242424242"
Agent: "Expiry?"
User: "12/2025"
Agent: "CVC?"
User: "123"
Agent: [Processes]
✅ Good for learning
⚠️ Card exposed in chat
⚠️ 5+ questions
```

**Production Pattern (This Implementation):**
```
Agent: "Use your Visa 4242?"
User: "Yes"
Agent: [Processes]
✅ Production security
✅ No card exposure
✅ 1 question
✅ Like Etsy/Instacart
```

---

## 🧪 Testing Scenarios

### Available Stripe Test Tokens

Your demo user has access to:

| Token ID | Brand | Last 4 | Status |
|----------|-------|--------|--------|
| `pm_card_visa` | Visa | 4242 | ✅ Always succeeds |
| `pm_card_mastercard` | Mastercard | 4444 | ✅ Always succeeds |

### Test Scenarios

#### Scenario 1: Default Card Purchase
```bash
Say: "Buy the $50 gift card"
Expected: Uses Visa 4242 automatically
Result: ✅ Instant success
```

#### Scenario 2: Choose Specific Card
```bash
Say: "I want the $25 card"
Agent shows: Visa 4242 or Mastercard 4444
Say: "Mastercard"
Expected: Uses Mastercard 4444
Result: ✅ Success with chosen card
```

#### Scenario 3: Browse Products
```bash
Say: "What do you have?"
Expected: Lists products, no payment prompt
Say: "The $100 one"
Expected: Shows payment options
Result: ✅ Natural flow
```

#### Scenario 4: Express Purchase
```bash
Say: "Buy me a gift card"
Expected: Asks which product
Say: "$50"
Expected: Shows payment methods
Say: "Default one"
Result: ✅ Uses Visa 4242
```

---

## 🔧 Configuration

### Add More Payment Methods

Edit `USERS_DB` in `app.py`:

```python
USERS_DB = {
    "demo_user": {
        "email": "demo@example.com",
        "name": "Demo User",
        "saved_payment_methods": [
            {
                "id": "pm_card_visa",
                "type": "card",
                "card": {
                    "brand": "visa",
                    "last4": "4242",
                    "exp_month": 12,
                    "exp_year": 2025
                },
                "is_default": True
            },
            # Add American Express:
            {
                "id": "pm_card_amex",
                "type": "card",
                "card": {
                    "brand": "amex",
                    "last4": "0005",
                    "exp_month": 3,
                    "exp_year": 2027
                },
                "is_default": False
            },
            # Add Discover:
            {
                "id": "pm_card_discover",
                "type": "card",
                "card": {
                    "brand": "discover",
                    "last4": "1117",
                    "exp_month": 8,
                    "exp_year": 2028
                },
                "is_default": False
            }
        ]
    }
}
```

**Available Stripe Test Tokens:**
- `pm_card_visa` - Visa 4242
- `pm_card_mastercard` - Mastercard 4444
- `pm_card_amex` - American Express 0005
- `pm_card_discover` - Discover 1117
- `pm_card_visa_debit` - Visa Debit 5556
- `pm_card_jcb` - JCB 0005

### Customize Products

```python
PRODUCTS = {
    "gift_card_25": {
        "name": "$25 Gift Card",
        "price": 2500,  # cents
        "currency": "usd",
        "description": "Perfect starter gift"
    },
    # Add new products:
    "premium_sub": {
        "name": "Premium Subscription",
        "price": 9999,  # $99.99
        "currency": "usd",
        "description": "1 year of premium features"
    }
}
```

### Modify Agent Personality

Edit system prompt in `app.py` (line ~170):

```python
{
    "role": "system",
    "content": f"""You are an autonomous AI shopping agent...
    
    [Customize personality here]
    
    Examples:
    - More casual: "Hey! Let's get you that gift card!"
    - More formal: "I shall process your purchase immediately."
    - With emojis: "🎉 Great choice! Processing now..."
    """
}
```

---

## 🔌 API Reference

### POST /chat

Main conversational endpoint.

**Request:**
```json
{
  "message": "I want to buy a gift card",
  "session_id": "user_session_123"
}
```

**Response (Purchase Completed):**
```json
{
  "response": "✅ Payment successful! Charged $50 to Visa 4242...",
  "session_id": "user_session_123",
  "pattern": "etsy_production",
  "gift_card_data": {
    "success": true,
    "payment_id": "pi_3AbCdEf123456789",
    "amount": 50.00,
    "currency": "USD",
    "product_name": "$50 Gift Card",
    "gift_card_code": "XNFK8H2M9PL4QR5T",
    "payment_method_used": "VISA ending in 4242",
    "message": "✅ Payment successful..."
  }
}
```

### GET /user/payment-methods

View saved payment methods.

**Response:**
```json
{
  "success": true,
  "payment_methods": [
    {
      "id": "pm_card_visa",
      "brand": "visa",
      "last4": "4242",
      "display": "VISA ending in 4242",
      "is_default": true
    }
  ],
  "user_name": "Demo User"
}
```

### GET /health

Health check.

**Response:**
```json
{
  "status": "healthy",
  "mode": "etsy_production_pattern",
  "pattern": "saved_payment_methods"
}
```

---

## 🔐 Security

### Current Implementation (Test Mode)

✅ **Secure Practices:**
- Uses Stripe test tokens (no real cards)
- Cards pre-tokenized before storage
- No card numbers in conversation
- PCI compliant pattern
- Test mode only

⚠️ **Demo Limitations:**
- Simulated user authentication
- In-memory storage (not persistent)
- CORS enabled for all origins
- No rate limiting

### Production Requirements

For real deployment:

#### Payment Security
- [ ] Real user authentication (OAuth 2.0)
- [ ] Stripe Customer objects per user
- [ ] Card management UI (add/remove)
- [ ] Production Stripe keys
- [ ] Webhook signature verification
- [ ] 3D Secure / SCA support

#### Application Security
- [ ] HTTPS everywhere
- [ ] Rate limiting (per user/IP)
- [ ] CSRF protection
- [ ] Input validation
- [ ] SQL injection prevention
- [ ] XSS protection

#### Infrastructure
- [ ] Database (PostgreSQL)
- [ ] Redis for sessions
- [ ] Load balancing
- [ ] CDN for static files
- [ ] Monitoring & logging
- [ ] Backup strategy

---

## 🌍 Real-World Examples

### How Major Platforms Use This Pattern

#### Etsy + ChatGPT
```
User: "Find me a birthday gift on Etsy"
ChatGPT: [Searches Etsy via API]
ChatGPT: "Found: Handmade jewelry box - $45"
User: "I'll take it"
ChatGPT: "Use your Visa 4242?"
User: "Yes"
[Etsy processes with saved card]
ChatGPT: "Order placed! Arrives Dec 28"
```

#### Instacart + ChatGPT
```
User: "Order groceries for dinner"
ChatGPT: [Browses Instacart]
ChatGPT: "Found: Chicken, pasta, sauce - $32"
User: "Add to cart"
ChatGPT: "Use your Mastercard 1234?"
User: "Yes"
[Instacart charges saved card]
ChatGPT: "Ordered! Delivery in 2 hours"
```

#### Your Implementation
```
User: "Buy me a gift card"
Agent: [Shows products]
Agent: "Found: $50 Gift Card"
User: "I'll take it"
Agent: "Use your Visa 4242?"
User: "Yes"
[Your app charges via Stripe]
Agent: "Done! Code: ABCD1234"
```

**Same pattern, different platform!**

---

## 📊 Monitoring & Debugging

### Backend Logs

```
🔧 Agent executing: get_saved_payment_methods
✅ Retrieved 2 saved payment methods for user: demo_user
🔧 Agent executing: process_payment_with_saved_method
📝 Arguments: {'product_id': 'gift_card_50', 'payment_method_id': 'pm_card_visa'}
🤖 Processing payment with saved method: visa 4242
✅ Payment Intent: pi_3AbC... - Status: succeeded
💬 Agent response: ✅ Payment successful!
```

### Stripe Dashboard

Monitor payments:
- [Test Payments](https://dashboard.stripe.com/test/payments)
- [Test Customers](https://dashboard.stripe.com/test/customers)
- [API Logs](https://dashboard.stripe.com/test/logs)

---

## 🚧 Roadmap

### Phase 1: Current (✅ Complete)
- [x] Saved payment methods
- [x] Production security pattern
- [x] One-click purchases
- [x] Gift card generation
- [x] Success modals

### Phase 2: Enhanced Features
- [ ] Real user authentication (OAuth)
- [ ] Database integration (PostgreSQL)
- [ ] Payment method management UI
- [ ] Multiple users
- [ ] Email delivery
- [ ] Order history

### Phase 3: Production Ready
- [ ] Production Stripe keys
- [ ] Webhook verification
- [ ] 3D Secure support
- [ ] Rate limiting
- [ ] Admin dashboard
- [ ] Analytics

### Phase 4: Scale
- [ ] Multi-currency
- [ ] Subscriptions
- [ ] Refunds
- [ ] Voice interface
- [ ] Mobile apps

---

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create feature branch
3. Test thoroughly
4. Update documentation
5. Submit pull request

---

## 📄 License

MIT License - See LICENSE file

---

## 🙏 Acknowledgments

- **OpenAI** for GPT-4o-mini and function calling
- **Stripe** for test tokens and excellent docs
- **Etsy** for pioneering ChatGPT commerce integration
- **Flask** community for the web framework

---

## 👨‍💻 Author

Built with ❤️ to demonstrate production-ready agentic commerce

- 🌐 Website: [your-website.com](https://your-website.com)
- 💼 LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)
- 🐦 Twitter: [@yourhandle](https://twitter.com/yourhandle)
- 📧 Email: your.email@example.com

---

## 📞 Support

- 📖 **Docs**: This README
- 💬 **Issues**: [GitHub Issues](https://github.com/yourusername/agentic-commerce/issues)
- 📧 **Email**: your.email@example.com

---

## ⭐ Show Your Support

If you find this useful:
- ⭐ Star on GitHub
- 🐦 Share on Twitter
- 💼 Add to portfolio
- 🍴 Fork and customize

---

## 🎓 Learning Resources

**Pattern Comparisons:**
- [Etsy + ChatGPT Integration](https://www.etsy.com/chatgpt)
- [Stripe Payment Methods](https://stripe.com/docs/payments/payment-methods)
- [PCI Compliance Guide](https://stripe.com/docs/security/guide)

**Technical Docs:**
- [OpenAI Function Calling](https://platform.openai.com/docs/guides/function-calling)
- [Stripe Test Tokens](https://stripe.com/docs/testing#tokens)
- [Flask Documentation](https://flask.palletsprojects.com/)

---

## 🚀 Quick Start Reminder

```bash
# 1. Install
pip install flask openai stripe python-dotenv

# 2. Configure .env with API keys

# 3. Run
python app.py

# 4. Open index.html

# 5. Say: "I want to buy a gift card"

# 6. Choose: "Use the Visa"

# 7. Done! 🎉
```

---

**🏪 Welcome to Production-Grade Agentic Commerce!**

**Pattern:** Etsy/Instacart Production Style  
**Security:** PCI Compliant Architecture  
**Status:** Production-Ready Demo  
**Version:** 2.0 (Production Pattern)

**Try it now:** Open the app and say "Buy me a gift card" - watch the one-click magic! ✨