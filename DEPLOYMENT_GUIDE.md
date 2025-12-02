# Quick Deployment Guide

This guide will help you deploy your email microservice to the cloud in under 10 minutes.

## 🎯 Recommended: Deploy to Render (Free)

### Step-by-Step Instructions

#### 1. Prepare Your GitHub Repository

```bash
# Make sure all files are committed
git add .
git commit -m "Prepare for deployment"
git push origin main
```

#### 2. Sign Up for Render

1. Go to https://render.com
2. Click "Get Started for Free"
3. Sign up with GitHub (recommended)

#### 3. Create a New Web Service

1. Click "New +" → "Web Service"
2. Connect your GitHub account (if not already connected)
3. Select your `microservice` repository
4. Fill in the details:
   - **Name**: `email-microservice` (or any name you prefer)
   - **Region**: Choose closest to you
   - **Branch**: `main`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn api:app`
   - **Instance Type**: `Free`

#### 4. Add Environment Variables

Before clicking "Create Web Service", scroll down to "Environment Variables" and add:

| Key | Value |
|-----|-------|
| `EMAIL_ADDRESS` | Your Gmail address |
| `EMAIL_PASSWORD` | Your Gmail App Password |

#### 5. Deploy!

1. Click "Create Web Service"
2. Wait 2-3 minutes for deployment
3. Your service will be live at: `https://email-microservice-xxxx.onrender.com`

#### 6. Test Your Service

```bash
# Replace with your actual Render URL
curl "https://email-microservice-xxxx.onrender.com/send-email/test@example.com?user_name=Test%20User"
```

### ⚡ Important Notes for Render Free Tier

- **Spin down after inactivity**: Your service will sleep after 15 minutes of inactivity
- **Wake up time**: First request after sleeping takes ~30 seconds
- **Solution**: Use a service like [UptimeRobot](https://uptimerobot.com) to ping your service every 14 minutes (free)

---

## 🚂 Alternative: Deploy to Railway

### Quick Steps

1. Go to https://railway.app
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your `microservice` repository
5. Railway auto-detects Flask and deploys automatically
6. Add environment variables:
   - Go to your project → Variables
   - Add `EMAIL_ADDRESS` and `EMAIL_PASSWORD`
7. Go to Settings → Generate Domain
8. Your service is live!

**Railway Free Tier**: $5 free credit per month, then $0.000231/GB-hour

---

## 🐍 Alternative: Deploy to PythonAnywhere

### Quick Steps

1. Sign up at https://www.pythonanywhere.com (free tier available)
2. Go to "Consoles" → Start a new Bash console
3. Clone your repository:
   ```bash
   git clone https://github.com/yourusername/microservice.git
   cd microservice
   pip install -r requirements.txt
   ```
4. Go to "Web" tab → "Add a new web app"
5. Choose "Flask" and Python 3.10
6. Set the path to your `api.py` file
7. Edit the WSGI configuration file to add environment variables:
   ```python
   import os
   os.environ['EMAIL_ADDRESS'] = 'your_email@gmail.com'
   os.environ['EMAIL_PASSWORD'] = 'your_app_password'
   ```
8. Click "Reload" on your web app

Your service will be at: `https://yourusername.pythonanywhere.com`

**PythonAnywhere Free Tier**: Always on, but limited to HTTP (not HTTPS) for free tier

---

## 🔐 Getting Your Gmail App Password

If you haven't set up a Gmail App Password yet:

1. Go to https://myaccount.google.com
2. Click "Security" in the left sidebar
3. Under "How you sign in to Google", click "2-Step Verification"
   - If not enabled, enable it first
4. Scroll down to "App passwords"
5. Click "App passwords"
6. Select "Mail" and "Other (Custom name)"
7. Enter "Email Microservice"
8. Click "Generate"
9. Copy the 16-character password (format: `xxxx xxxx xxxx xxxx`)
10. Use this password in your `EMAIL_PASSWORD` environment variable

---

## 📤 After Deployment

### Share Your API with Others

Once deployed, share this information:

**API Endpoint:**
```
https://your-service-url.com/send-email/{email}?user_name={name}
```

**Example Usage:**
```bash
curl "https://your-service-url.com/send-email/john@example.com?user_name=John%20Doe"
```

**Python Example:**
```python
import requests

response = requests.get(
    'https://your-service-url.com/send-email/john@example.com',
    params={'user_name': 'John Doe'}
)
print(response.json())
```

### Monitor Your Service

- **Render**: Check logs in the Render dashboard
- **Railway**: View logs in the Railway project dashboard
- **PythonAnywhere**: Check error logs in the Web tab

---

## 🆘 Common Issues

### Issue: "Authentication failed" error

**Solution**: Double-check your Gmail App Password in environment variables

### Issue: Service is slow to respond

**Solution**: 
- Render free tier: Service is waking up from sleep (normal)
- Use UptimeRobot to keep it awake

### Issue: "Module not found" error

**Solution**: Ensure `requirements.txt` is correct and build command ran successfully

### Issue: Can't access the service

**Solution**: 
- Check if deployment succeeded in platform dashboard
- Verify the URL is correct
- Check platform logs for errors

---

## 🎉 You're Done!

Your microservice is now live and accessible from anywhere! Share the URL with your team or integrate it into your applications.

For detailed API documentation, see the main [README.md](README.md).

