# Stock Tracker Agent

An AI-powered agent that tracks selected stock prices, analyzes market news when significant price changes occur, and keeps you informed via automated SMS messages. You can also interact with the agent by sending SMS commands to add or remove stocks from your tracker list.

![Stock Tracker Agent Diagram](docs/example.jpg)

## 🏗️ Architecture

![Multi-Provider Architecture](docs/architecture.png)

The Stock Tracker Agent now supports **multiple AI and SMS providers** with automatic detection and routing:
- **AI**: OpenAI or Google Gemini (auto-detected)
- **SMS**: Twilio (international) or Bulk SMS BD (Bangladesh) - auto-routed by phone number

---

## 🎯 Use Case

- **Monitor** stocks for significant price movements
- **Receive** concise market news summaries when price changes are detected
- **Get** instant SMS alerts for actionable events
- **Control** your tracker list by sending SMS commands (add/remove stocks)

---

## 🚀 Features

- **Automated stock tracking and alerting**
- **Multi-AI Provider Support**: Choose between OpenAI or Google Gemini
- **Multi-SMS Provider Support**: 
  - Automatic routing for Bangladeshi numbers via Bulk SMS BD
  - International numbers via Twilio
- **Market news analysis** using AI
- **Interactive SMS commands** to manage your tracker list
- **FastAPI web service** for deployment
- **Test and research modes** for local development

---

## 📋 Prerequisites

- Python 3.11+
- **AI Provider** (choose one):
  - OpenAI API key, OR
  - Google Gemini API key
- **SMS Provider** (based on your location):
  - Twilio account (for international numbers)
  - Bulk SMS BD account (for Bangladeshi numbers)
- [requirements.txt](requirements.txt) dependencies

---

## ⚙️ Environment Setup

Create a `.env` file in the project root with the following variables (see `.env.example`):

### AI Provider Configuration

Choose **OpenAI** or **Gemini** (or both - the system will auto-detect):

```env
# Optional: Specify preferred provider (openai or gemini)
AI_PROVIDER=openai

# OpenAI (if using)
OPENAI_API_KEY=sk-proj-your-key-here

# Google Gemini (if using)
GEMINI_API_KEY=your-gemini-api-key
```

### SMS Provider Configuration

The system **automatically detects** which SMS provider to use based on your phone number:
- **Bangladeshi numbers** (starting with +880, 880, or 01): Uses Bulk SMS BD
- **Other numbers**: Uses Twilio

```env
# For Twilio (international numbers)
TWILIO_PHONE_NUMBER=your_twilio_phone_number
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token

# For Bulk SMS BD (Bangladeshi numbers)
BULKSMSBD_API_KEY=your_bulksmsbd_api_key
BULKSMSBD_SENDER_ID=8809617623950

# Your phone number
TARGET_PHONE_NUMBER=your_personal_phone_number

# Webhook URL (for Twilio)
WEBHOOK_URL=your_twilio_webhook_url
```

> **Notes:**  
> - For **Bangladeshi numbers**, format as `+8801XXXXXXXXX` or `01XXXXXXXXX`
> - `WEBHOOK_URL` should be the exact public URL Twilio uses to POST to `/receive-message`
> - You only need to configure the SMS provider you'll be using
> - **Bangladeshi users**: See `.env.example.bangladesh` for a simplified setup

---

## 🔧 Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd stock-tracker-agent
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your credentials
   ```

4. **Configure your providers**: See the [Multi-Provider Guide](docs/MULTI_PROVIDER_GUIDE.md) for detailed setup instructions

---

## 🚀 Running the Project

### FastAPI Deployment

Run the agent as a web service using FastAPI and Uvicorn:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

- The `/receive-message` endpoint processes incoming SMS messages from Twilio.
- The agent tracks stocks and sends alerts automatically.

### Twilio Setup

1. Set up your Twilio phone number and credentials in `.env`.
2. Configure Twilio to POST incoming SMS to your server's `/receive-message` endpoint.
3. Only messages from your `TARGET_PHONE_NUMBER` will be processed.
4. Make sure `WEBHOOK_URL` in your `.env` matches the public URL Twilio uses to reach your endpoint.

### SMS Commands

You can instruct the agent to manage your stock tracker list via plain text SMS command such as:

- **Add a stock**: e.g., `Start tracking AAPL`
- **Remove a stock**: e.g., `Stop tracking MSFT`
- **List tracked stocks**: e.g., `What stocks am I tracking?`
- **Get stock price**: e.g., `What is the price of AAPL?`

- The agent will confirm actions and update your tracker list.

### Test Mode

You can run the agent in test mode for local testing:

```bash
python main.py -test
```

- This starts a chat terminal for manual interaction and runs the stock tracker every minute.

To trigger a research pipeline for a specific stock:

```bash
python main.py -test -research <SYMBOL>
```

Example:
```bash
python main.py -test -research AAPL
```

---

## 🐳 Docker Deployment

### Build and Run

1. Build the Docker image:
   ```bash
   docker build -t stock-tracker-agent .
   ```

2. Run with Docker:
   ```bash
   docker run -p 8000:8000 --env-file .env stock-tracker-agent
   ```

3. Or use Docker Compose (if you have a `docker-compose.yml`):
   ```bash
   docker-compose up --build
   ```

---

## 🛠️ Project Structure

```
stock-tracker-agent/
├── main.py                # FastAPI app and entry point
├── lib/                   # Core logic (agents, SMS, stock checker, tools, tracker)
├── resources/             # Data files (alert history, tracker list)
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
└── README.md              # This file
```

---

## 📝 How It Works

1. **Tracking**: The agent checks prices for stocks in your tracker list.
2. **Alerting**: If a stock moves >1% up or down from previous close, the agent:
   - Runs a research pipeline to analyze news and market events
   - Summarizes findings in under 160 characters
   - Sends an SMS alert to your phone
3. **Interaction**: You can add/remove stocks by sending SMS commands to the agent.

---

## 🐛 Troubleshooting

- Ensure your `.env` variables are correct and match your Twilio/OpenAI accounts.
- Check Twilio webhook configuration for correct endpoint and authentication.
- Make sure `WEBHOOK_URL` matches the public URL Twilio uses.
- Review logs for error details.

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## 📞 Support

For issues and questions:
- Create an issue in the repository
- Check existing documentation
- Review logs for error details

---

**Enjoy automated stock tracking and market insights delivered straight to