# 🚀 Quick Start Guide

Get your email microservice deployed in 5 minutes!

## Option 1: Deploy to Render (Easiest)

### Prerequisites
- GitHub account
- Gmail account with App Password

### Steps

1. **Push to GitHub:**
   ```bash
   git add .
   git commit -m "Ready for deployment"
   git push origin main
   ```

2. **Deploy on Render:**
   - Go to https://render.com and sign up
   - Click "New +" → "Web Service"
   - Connect your GitHub repo
   - Use these settings:
     - Build Command: `pip install -r requirements.txt`
     - Start Command: `gunicorn api:app`
   - Add environment variables:
     - `EMAIL_ADDRESS`: your_email@gmail.com
     - `EMAIL_PASSWORD`: your_gmail_app_password
   - Click "Create Web Service"

3. **Done!** Your API is live at: `https://your-service.onrender.com`

### Test Your API

```bash
curl "https://your-service.onrender.com/send-email/test@example.com?user_name=Test%20User"
```

## Option 2: Test Locally First

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Create .env file:**
   ```bash
   cp env.example .env
   ```
   
   Edit `.env` with your credentials:
   ```
   EMAIL_ADDRESS=your_email@gmail.com
   EMAIL_PASSWORD=your_app_password
   ```

3. **Run the service:**
   ```bash
   python api.py
   ```

4. **Test it:**
   ```bash
   curl "http://localhost:8080/send-email/test@example.com?user_name=Test"
   ```

## 📧 Getting Gmail App Password

1. Go to https://myaccount.google.com/security
2. Enable "2-Step Verification" if not already enabled
3. Search for "App passwords" 
4. Create new app password for "Mail"
5. Copy the 16-character password
6. Use it as your `EMAIL_PASSWORD`

## 📖 Full Documentation

- [README.md](README.md) - Complete API documentation
- [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) - Detailed deployment instructions

## 🎯 API Usage

**Endpoint:**
```
GET /send-email/{email}?user_name={name}
```

**Example:**
```python
import requests

response = requests.get(
    'https://your-service.com/send-email/john@example.com',
    params={'user_name': 'John Doe'}
)
print(response.json())
```

That's it! Your microservice is ready to use! 🎉

