# Create a new file: contact_app/email_backends.py

from django.core.mail.backends.base import BaseEmailBackend
import sys

class ConsoleEmailBackend(BaseEmailBackend):
    """
    Custom email backend that prints emails to console with nice formatting
    """
    def send_messages(self, email_messages):
        """Send messages to console"""
        if not email_messages:
            return 0
        
        for message in email_messages:
            print("\n" + "="*80)
            print("📧 SERVERLESS PREDICTION EMAIL")
            print("="*80)
            print(f"From: {message.from_email}")
            print(f"To: {', '.join(message.to)}")
            print(f"Subject: {message.subject}")
            print("-"*80)
            print("Body:")
            print("-"*80)
            
            # Print plain text body
            if message.body:
                print(message.body)
            
            # Print HTML body if exists
            if hasattr(message, 'alternatives') and message.alternatives:
                for alternative in message.alternatives:
                    if alternative[1] == 'text/html':
                        print("\nHTML Version:")
                        print("-"*80)
                        print(alternative[0][:500] + "..." if len(alternative[0]) > 500 else alternative[0])
            
            print("="*80 + "\n")
            sys.stdout.flush()
        
        return len(email_messages)