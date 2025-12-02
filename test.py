"""
Example usage of the Email Microservice API

Replace YOUR_SERVICE_URL with your actual deployed service URL
"""
import requests

# Replace this with your actual service URL after deployment
SERVICE_URL = "http://localhost:8080"  # For local testing
# SERVICE_URL = "https://your-service.onrender.com"  # For production

def test_basic_email():
    """Test sending email without username"""
    print("Testing basic email...")
    response = requests.get(f'{SERVICE_URL}/send-email/test@example.com')
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_email_with_username():
    """Test sending email with custom username"""
    print("Testing email with username...")
    response = requests.get(
        f'{SERVICE_URL}/send-email/john@example.com',
        params={'user_name': 'John Doe'}
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}\n")

if __name__ == "__main__":
    print("=" * 50)
    print("Email Microservice API Test")
    print("=" * 50 + "\n")
    
    try:
        test_basic_email()
        test_email_with_username()
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to service.")
        print("Make sure the service is running!")
        print("For local testing, run: python api.py")
    except Exception as e:
        print(f"Error: {e}")