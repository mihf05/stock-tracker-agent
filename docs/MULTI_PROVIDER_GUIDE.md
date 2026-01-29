# Multi-Provider Support Guide

This document explains how to use the multi-provider support for AI and SMS services in the Stock Tracker Agent.

---

## 🤖 AI Provider Support

The Stock Tracker Agent supports both **OpenAI** and **Google Gemini** as AI providers.

### Configuration

Add one or both API keys to your `.env` file:

```env
# OpenAI
OPENAI_API_KEY=sk-proj-your-key-here

# Google Gemini
GEMINI_API_KEY=your-gemini-api-key

# Optional: Specify preferred provider
AI_PROVIDER=openai  # or 'gemini'
```

### How It Works

1. **Auto-Detection**: If you don't set `AI_PROVIDER`, the system will automatically use whichever API key is available
2. **Priority**: If both keys are available and no preference is set, OpenAI is used by default
3. **Model Mapping**: The system automatically maps model preferences to the appropriate models:

| Preference | OpenAI Model | Gemini Model |
|------------|--------------|--------------|
| `mini` | gpt-4o-mini | gemini-2.0-flash-exp |
| `standard` | gpt-4o | gemini-2.0-flash-exp |
| `advanced` | gpt-4.1 | gemini-exp-1206 |

### Getting API Keys

**OpenAI:**
1. Visit [platform.openai.com](https://platform.openai.com)
2. Create an account or sign in
3. Go to API Keys section
4. Create a new API key

**Google Gemini:**
1. Visit [ai.google.dev](https://ai.google.dev)
2. Click "Get API Key"
3. Create a new API key in Google AI Studio

---

## 📱 SMS Provider Support

The Stock Tracker Agent supports both **Twilio** (international) and **Bulk SMS BD** (Bangladesh).

### Automatic Routing

The system **automatically detects** which SMS provider to use based on the phone number format:

- **Bangladeshi numbers**: `+880`, `880`, or `01` prefix → Uses **Bulk SMS BD**
- **Other numbers**: Uses **Twilio**

### Configuration

#### For Twilio (International Numbers)

```env
TWILIO_PHONE_NUMBER=+1234567890
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token
TARGET_PHONE_NUMBER=+1234567890
WEBHOOK_URL=https://your-domain.com/receive-message
```

#### For Bulk SMS BD (Bangladeshi Numbers)

```env
BULKSMSBD_API_KEY=your_api_key
BULKSMSBD_SENDER_ID=8809617623950
TARGET_PHONE_NUMBER=+8801712345678
```

### Phone Number Formats

**Bangladeshi Numbers** (any of these formats work):
- `+8801712345678`
- `8801712345678`
- `01712345678`

**International Numbers**:
- `+1234567890` (with country code)

### Getting Bulk SMS BD Credentials

1. Visit [bulksmsbd.net](http://bulksmsbd.net)
2. Create an account
3. Get your API key from the dashboard
4. Get an approved Sender ID (e.g., `8809617623950`)

### API Response Codes

When using Bulk SMS BD, you may encounter these response codes:

| Code | Meaning |
|------|---------|
| 202 | SMS Submitted Successfully ✅ |
| 1001 | Invalid Number |
| 1002 | Sender ID not correct/disabled |
| 1003 | Required fields missing |
| 1005 | Internal Error |
| 1006 | Balance Validity Not Available |
| 1007 | Balance Insufficient |
| 1031 | Account Not Verified |
| 1032 | IP Not Whitelisted |

### Checking SMS Balance

For Bulk SMS BD users, you can check your account balance:

```bash
python lib/check_sms_balance.py
```

---

## 🔧 Testing

### Test SMS Sending

You can test SMS sending in the terminal chat mode:

```bash
python main.py -test
```

Then send a message like "What is the price of AAPL?"

### Test AI Provider

The system will log which AI provider and model it's using:

```
Using openai with model: gpt-4o-mini
```

or

```
Using gemini with model: gemini-2.0-flash-exp
```

---

## 🐛 Troubleshooting

### AI Provider Issues

**Error: "No AI provider available"**
- Make sure you have set either `OPENAI_API_KEY` or `GEMINI_API_KEY` in your `.env` file
- Verify your API key is valid and has the correct format

**Wrong provider being used:**
- Set `AI_PROVIDER=openai` or `AI_PROVIDER=gemini` explicitly in your `.env`

### SMS Provider Issues

**Bulk SMS BD - Error 1007 (Balance Insufficient):**
- Check your balance using `python lib/check_sms_balance.py`
- Recharge your account at bulksmsbd.net

**Bulk SMS BD - Error 1032 (IP Not Whitelisted):**
- Contact Bulk SMS BD support to whitelist your server's IP address

**Twilio not working:**
- Verify all Twilio credentials are correct
- Check that your Twilio phone number is active
- Ensure `WEBHOOK_URL` matches your public endpoint exactly

**Messages not being sent:**
- Check the console logs for error messages
- Verify your phone number format is correct
- Ensure you have sufficient balance/credits

---

## 💡 Best Practices

1. **Use Environment Variables**: Never commit API keys to version control
2. **Monitor Balance**: Regularly check your SMS provider balance
3. **Test First**: Use test mode before deploying to production
4. **Error Handling**: Check console logs for detailed error messages
5. **Phone Format**: Always use international format for phone numbers (`+` prefix)

---

## 📞 Support

For provider-specific issues:

- **OpenAI**: [help.openai.com](https://help.openai.com)
- **Google Gemini**: [ai.google.dev/support](https://ai.google.dev/support)
- **Twilio**: [support.twilio.com](https://support.twilio.com)
- **Bulk SMS BD**: Contact their support team

For application issues, create an issue in the repository.
