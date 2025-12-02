# Email Microservice API

A Flask-based microservice for sending welcome emails. This service can be deployed to various cloud platforms and accessed via HTTP requests.

## 🚀 Features

- Send customized welcome emails via API
- RESTful API endpoint
- Error handling with detailed SMTP error codes
- Easy deployment to cloud platforms

## 📋 API Documentation

### Endpoint

```
GET /send-email/<user_email>
```

### Parameters

- **user_email** (required, path parameter): The recipient's email address
- **user_name** (optional, query parameter): The recipient's name for personalization

### Example Requests

**Basic request:**
```bash
curl https://your-service-url.com/send-email/john@example.com
```

**With custom username:**
```bash
curl "https://your-service-url.com/send-email/john@example.com?user_name=John%20Doe"
```

**Using Python:**
```python
import requests

# Basic request
response = requests.get('https://your-service-url.com/send-email/john@example.com')
print(response.json())

# With username
response = requests.get(
    'https://your-service-url.com/send-email/john@example.com',
    params={'user_name': 'John Doe'}
)
print(response.json())
```

**Using JavaScript:**
```javascript
// Basic request
fetch('https://your-service-url.com/send-email/john@example.com')
  .then(response => response.json())
  .then(data => console.log(data));

// With username
fetch('https://your-service-url.com/send-email/john@example.com?user_name=John%20Doe')
  .then(response => response.json())
  .then(data => console.log(data));
```

### Response Format

**Success Response:**
```json
{
  "user_email": "john@example.com",
  "Status": "Queued. Thank you!"
}
```

**Error Response:**
```json
{
  "Error code": 535,
  "Error message": "Authentication failed. The server response was: {}",
  "Status": "Unsuccessful!"
}
```

## 🛠️ Local Development Setup

### Prerequisites

- Python 3.11+
- Gmail account with App Password enabled

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/microservice.git
cd microservice
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file:
```bash
cp .env.example .env
```

5. Edit `.env` with your credentials:
```
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
```

### Getting Gmail App Password

1. Go to your Google Account settings
2. Navigate to Security → 2-Step Verification
3. Scroll down to "App passwords"
4. Generate a new app password for "Mail"
5. Copy the 16-character password to your `.env` file

### Running Locally

```bash
python api.py
```

The service will be available at `http://localhost:8080`

Test it:
```bash
curl "http://localhost:8080/send-email/test@example.com?user_name=Test%20User"
```

## ☁️ Deployment Options

### Option 1: Render (Recommended - Free Tier Available)

1. **Push your code to GitHub**
2. **Go to [Render](https://render.com)** and sign up
3. **Create a new Web Service:**
   - Connect your GitHub repository
   - Name: `email-microservice`
   - Environment: `Python 3`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn api:app`
4. **Add Environment Variables:**
   - `EMAIL_ADDRESS`: Your Gmail address
   - `EMAIL_PASSWORD`: Your Gmail app password
5. **Deploy!** Render will provide you with a URL like `https://email-microservice-xxxx.onrender.com`

**Note:** Free tier may spin down after inactivity (takes ~30s to wake up on first request)

### Option 2: Railway

1. **Push your code to GitHub**
2. **Go to [Railway](https://railway.app)** and sign up
3. **Create New Project → Deploy from GitHub**
4. **Select your repository**
5. **Add Environment Variables:**
   - `EMAIL_ADDRESS`
   - `EMAIL_PASSWORD`
6. Railway will auto-detect Flask and deploy
7. Generate a domain in Settings

### Option 3: PythonAnywhere

1. **Sign up at [PythonAnywhere](https://www.pythonanywhere.com)**
2. **Upload your code** via Git or Files
3. **Create a new Web App:**
   - Choose Flask
   - Python 3.11
   - Point to your `api.py` file
4. **Set environment variables** in the WSGI configuration file
5. **Reload** your web app

### Option 4: Heroku

1. **Install Heroku CLI**
2. **Login and create app:**
```bash
heroku login
heroku create your-email-microservice
```

3. **Set environment variables:**
```bash
heroku config:set EMAIL_ADDRESS=your_email@gmail.com
heroku config:set EMAIL_PASSWORD=your_app_password
```

4. **Deploy:**
```bash
git push heroku main
```

## 🔒 Security Notes

- **Never commit** `.env` or `app.txt` files (they're in `.gitignore`)
- Use environment variables for all sensitive data
- Gmail App Passwords are safer than your main password
- Consider rate limiting for production use
- Use HTTPS endpoints only in production

## 📦 Project Structure

```
microservice/
├── api.py              # Main Flask application
├── test.py             # Example usage/testing
├── requirements.txt    # Python dependencies
├── Procfile           # Heroku/Render process file
├── render.yaml        # Render deployment config
├── runtime.txt        # Python version specification
├── .env.example       # Environment variables template
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## 🧪 Testing Your Deployed Service

Once deployed, test with:

```bash
# Replace YOUR_SERVICE_URL with your actual deployment URL
curl "https://YOUR_SERVICE_URL/send-email/test@example.com?user_name=Test%20User"
```

## 🤝 Sharing with Others

After deployment, share:

1. **Your API URL** (e.g., `https://your-service.onrender.com`)
2. **API Documentation** (from this README)
3. **Example requests** (see API Documentation section above)

Others can use your service by making HTTP GET requests to:
```
https://your-service-url.com/send-email/{email}?user_name={name}
```

## 📝 License

MIT License - feel free to use this for your projects!

## 🐛 Troubleshooting

**Email not sending:**
- Verify Gmail App Password is correct
- Check if 2-Step Verification is enabled on your Google account
- Ensure environment variables are set correctly

**Service not responding:**
- Check deployment logs on your hosting platform
- Verify all dependencies are installed
- Ensure PORT environment variable is set (if required by platform)

**SMTP Errors:**
- See the SMTP_ERROR_CODES dictionary in `api.py` for detailed error meanings
- Most common: 535 (authentication failed) - check your app password

## 📧 Contact

For issues or questions, please open an issue on GitHub.

