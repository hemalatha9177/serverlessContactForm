# create_test_email.py
import os
import django
import sys

# Setup Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'serverless_contact_form.settings')
django.setup()

from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags

# Test email
subject = "🚀 Test Email from Serverless Predictions"
message = "This is a test email to verify email configuration is working."
html_message = render_to_string('email/prediction_results.html', {
    'message': {
        'name': 'Test User',
        'subject': 'Test Prediction',
        'get_prediction_type_display': lambda: 'Sales Prediction',
        'id': 999
    },
    'results': {
        'predicted_sales': 150000,
        'growth_rate_percent': 15.5,
        'confidence_score': 85.3
    },
    'prediction_type': 'Sales Prediction',
    'timestamp': '2024-01-01 12:00:00',
    'response_data': {
        'execution_time_ms': 234
    }
})

print("Sending test email...")
try:
    send_mail(
        subject=subject,
        message=message,
        from_email='lambda-predictions@serverless.com',
        recipient_list=['test@example.com'],
        html_message=html_message,
        fail_silently=False,
    )
    print("✅ Test email sent successfully!")
    print("Check your console for the email output.")
except Exception as e:
    print(f"❌ Failed to send test email: {e}")