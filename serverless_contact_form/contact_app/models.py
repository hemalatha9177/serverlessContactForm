# contact_app/models.py - COMPLETE VERSION
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import json
import re
import random
import numpy as np
from datetime import datetime, timedelta
from textblob import TextBlob

class ContactMessage(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    PREDICTION_TYPES = [
        ('sales', 'Sales Prediction'),
        ('weather', 'Weather Forecast'),
        ('stock', 'Stock Prediction'),
        ('sentiment', 'Sentiment Analysis'),
        ('price', 'Price Estimation'),
        ('demand', 'Demand Forecasting'),
        ('health', 'Health Risk Assessment'),
        ('loan', 'Loan Approval Prediction'),
        ('custom', 'Custom Prediction'),
    ]
    
    # Basic fields
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='contact_messages')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    
    # Prediction fields
    prediction_type = models.CharField(max_length=50, choices=PREDICTION_TYPES, null=True, blank=True)
    
    # Status fields
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)
    
    # Data fields
    input_data = models.JSONField(null=True, blank=True)
    response_data = models.JSONField(null=True, blank=True)
    
    # Email fields - MAKE SURE THESE EXIST
    email_sent = models.BooleanField(default=False)
    email_sent_at = models.DateTimeField(null=True, blank=True)
    email_subject = models.CharField(max_length=255, null=True, blank=True)
    email_body = models.TextField(null=True, blank=True)
    email_content = models.TextField(null=True, blank=True) 
    
    def __str__(self):
        return f"{self.subject} - {self.get_prediction_type_display() or 'General'}"
    
    # [Keep all your existing methods here - simulate_lambda_processing, etc.]
    # Make sure to copy ALL methods from your previous models.py
    
    def extract_prediction_type(self):
        """Extract prediction type from subject/message"""
        if self.prediction_type and self.prediction_type != 'auto':
            return self.prediction_type
            
        subject_lower = self.subject.lower()
        message_lower = self.message.lower()
        
        prediction_map = {
            'sales': ['sales', 'revenue', 'profit', 'quarter'],
            'weather': ['weather', 'temperature', 'forecast', 'rain'],
            'stock': ['stock', 'market', 'investment', 'share'],
            'sentiment': ['sentiment', 'opinion', 'review', 'feedback'],
            'price': ['price', 'cost', 'estimate', 'value'],
            'demand': ['demand', 'supply', 'inventory', 'order'],
            'health': ['health', 'risk', 'medical', 'symptom'],
            'loan': ['loan', 'credit', 'mortgage', 'approval']
        }
        
        for pred_type, keywords in prediction_map.items():
            for keyword in keywords:
                if keyword in subject_lower or keyword in message_lower:
                    self.prediction_type = pred_type
                    self.save()
                    return pred_type
        
        self.prediction_type = 'custom'
        self.save()
        return 'custom'
    
    def extract_input_parameters(self):
        """Extract parameters from message"""
        params = {
            'numbers': [],
            'dates': [],
            'keywords': [],
            'locations': [],
            'products': [],
            'text_features': {}
        }
        
        # Extract numbers
        numbers = re.findall(r'\d+\.?\d*', self.message)
        params['numbers'] = [float(num) for num in numbers]
        
        # Extract locations
        locations = ['new york', 'london', 'tokyo', 'paris', 'delhi']
        for loc in locations:
            if loc in self.message.lower():
                params['locations'].append(loc.title())
        
        # Text features
        blob = TextBlob(self.message)
        params['text_features'] = {
            'word_count': len(self.message.split()),
            'char_count': len(self.message),
            'sentiment': blob.sentiment.polarity,
        }
        
        self.input_data = params
        self.save()
        return params
    
    def simulate_lambda_processing(self):
        """Main Lambda function simulation"""
        print(f"[LAMBDA] Starting processing for message {self.id}")
        
        # Extract prediction type
        pred_type = self.extract_prediction_type()
        print(f"[LAMBDA] Prediction type: {pred_type}")
        
        # Extract input parameters
        params = self.extract_input_parameters()
        
        # Process based on type
        self.status = 'processing'
        self.save()
        
        # [Copy all your _process_ methods here]
        # For brevity, I'll include one as example:
        if pred_type == 'sales':
            result = self._process_sales_prediction(params)
        elif pred_type == 'weather':
            result = self._process_weather_prediction(params)
        elif pred_type == 'stock':
            result = self._process_stock_prediction(params)
        elif pred_type == 'sentiment':
            result = self._process_sentiment_analysis(params)
        elif pred_type == 'price':
            result = self._process_price_estimation(params)
        elif pred_type == 'demand':
            result = self._process_demand_forecast(params)
        elif pred_type == 'health':
            result = self._process_health_assessment(params)
        elif pred_type == 'loan':
            result = self._process_loan_prediction(params)
        else:
            result = self._process_custom_prediction(params)
        
        # Prepare response
        response = {
            'success': True,
            'lambda_function': f'predict-{pred_type}',
            'prediction_type': pred_type,
            'prediction_type_display': self.get_prediction_type_display(),
            'input_parameters': params,
            'timestamp': timezone.now().isoformat(),
            'results': result,
        }
        
        self.response_data = response
        self.status = 'completed'
        self.processed_at = timezone.now()
        self.save()
        
        print(f"[LAMBDA] Processing completed successfully")
        return response
    
    def _process_sales_prediction(self, params):
        """Process sales prediction"""
        numbers = params.get('numbers', [])
        
        if numbers:
            base = sum(numbers) / len(numbers)
            predicted = base * 1.15
            confidence = 75 + len(numbers) * 5
        else:
            base = 100000
            predicted = 115000
            confidence = 70
        
        return {
            'current_sales': round(base, 2),
            'predicted_sales': round(predicted, 2),
            'growth_rate': round(((predicted - base) / base * 100), 2),
            'confidence': min(confidence, 95),
            'recommendation': 'Increase marketing budget' if predicted > base * 1.1 else 'Maintain current strategy'
        }
    
    def _process_weather_prediction(self, params):
        """Process weather prediction"""
        locations = params.get('locations', ['Unknown'])
        location = locations[0] if locations else 'Unknown'
        
        forecast = []
        for i in range(5):
            date = datetime.now() + timedelta(days=i)
            forecast.append({
                'date': date.strftime('%Y-%m-%d'),
                'day': date.strftime('%A'),
                'temperature': random.randint(15, 30),
                'condition': random.choice(['Sunny', 'Partly Cloudy', 'Cloudy', 'Rainy'])
            })
        
        return {
            'location': location,
            'forecast': forecast,
            'current_temp': forecast[0]['temperature'],
            'current_condition': forecast[0]['condition']
        }
    
    def _process_stock_prediction(self, params):
        """Process stock prediction"""
        symbols = ['AAPL', 'GOOGL', 'MSFT', 'AMZN']
        symbol = 'AAPL'
        
        for s in symbols:
            if s.lower() in self.message.lower():
                symbol = s
                break
        
        current_price = random.uniform(100, 500)
        predicted_price = current_price * (1 + random.uniform(-0.1, 0.15))
        
        return {
            'symbol': symbol,
            'current_price': round(current_price, 2),
            'predicted_price': round(predicted_price, 2),
            'change_percent': round(((predicted_price - current_price) / current_price * 100), 2),
            'recommendation': 'BUY' if predicted_price > current_price * 1.05 else 'SELL' if predicted_price < current_price * 0.95 else 'HOLD'
        }
    
    def _process_sentiment_analysis(self, params):
        """Process sentiment analysis"""
        blob = TextBlob(self.message)
        polarity = blob.sentiment.polarity
        
        if polarity > 0.3:
            sentiment = 'Positive'
        elif polarity < -0.3:
            sentiment = 'Negative'
        else:
            sentiment = 'Neutral'
        
        return {
            'sentiment': sentiment,
            'polarity': round(polarity, 3),
            'confidence': round(abs(polarity) * 100, 1),
            'word_count': params['text_features']['word_count']
        }
    
    def _process_price_estimation(self, params):
        """Process price estimation"""
        numbers = params.get('numbers', [100000])
        
        if numbers:
            base_price = numbers[0]
        else:
            base_price = 100000
        
        estimated_price = base_price * random.uniform(0.8, 1.2)
        
        return {
            'estimated_price': round(estimated_price, 2),
            'price_range': (
                round(estimated_price * 0.9, 2),
                round(estimated_price * 1.1, 2)
            ),
            'confidence': random.randint(70, 90)
        }
    
    def _process_demand_forecast(self, params):
        """Process demand forecast"""
        numbers = params.get('numbers', [100])
        
        if numbers:
            base_demand = numbers[0]
        else:
            base_demand = 100
        
        forecasted = base_demand * random.uniform(0.9, 1.3)
        
        return {
            'forecasted_demand': round(forecasted, 2),
            'growth_percent': round(((forecasted - base_demand) / base_demand * 100), 2),
            'seasonal_factor': round(random.uniform(0.8, 1.4), 2)
        }
    
    def _process_health_assessment(self, params):
        """Process health assessment"""
        age = None
        age_match = re.search(r'(\d+)\s*years?', self.message.lower())
        if age_match:
            age = int(age_match.group(1))
        
        risk_score = random.uniform(0.5, 3.0)
        
        if risk_score > 2.0:
            risk_level = 'High'
        elif risk_score > 1.3:
            risk_level = 'Moderate'
        else:
            risk_level = 'Low'
        
        return {
            'risk_level': risk_level,
            'risk_score': round(risk_score, 2),
            'age_considered': age if age else 'Not specified',
            'recommendation': 'Consult doctor' if risk_level == 'High' else 'Regular checkup'
        }
    
    def _process_loan_prediction(self, params):
        """Process loan prediction"""
        numbers = params.get('numbers', [50000, 20000])
        
        income = numbers[0] if len(numbers) > 0 else 50000
        loan_amount = numbers[1] if len(numbers) > 1 else 20000
        
        dti = (loan_amount / income * 100) if income > 0 else 40
        
        if dti < 30:
            approval_prob = random.randint(80, 95)
            decision = 'Likely Approved'
        elif dti < 45:
            approval_prob = random.randint(60, 79)
            decision = 'Possible Approval'
        else:
            approval_prob = random.randint(30, 59)
            decision = 'Needs Review'
        
        return {
            'approval_probability': approval_prob,
            'decision': decision,
            'dti_ratio': round(dti, 1),
            'interest_rate': round(random.uniform(3.5, 9.0), 2)
        }
    
    def _process_custom_prediction(self, params):
        """Process custom prediction"""
        return {
            'analysis': 'Custom prediction completed',
            'insights': [
                'Pattern recognized in input data',
                'Contextual analysis applied',
                'Results based on statistical modeling'
            ],
            'confidence': random.randint(60, 85)
        }
    
    def generate_email_content(self):
        """Generate email content to send to user"""
        results = self.response_data.get('results', {}) if self.response_data else {}
        
        email_body = f"""
Dear {self.name},

Your prediction request has been processed successfully!

PREDICTION DETAILS:
- Request ID: {self.id}
- Type: {self.get_prediction_type_display()}
- Submitted: {self.created_at.strftime('%Y-%m-%d %H:%M')}
- Processed: {self.processed_at.strftime('%Y-%m-%d %H:%M') if self.processed_at else 'Processing...'}

RESULTS:
"""
        
        if self.prediction_type == 'sales':
            email_body += f"""
- Current Sales: ${results.get('current_sales', 0):,.2f}
- Predicted Sales: ${results.get('predicted_sales', 0):,.2f}
- Growth Rate: {results.get('growth_rate', 0):.1f}%
- Confidence: {results.get('confidence', 0):.1f}%
- Recommendation: {results.get('recommendation', 'N/A')}
"""
        elif self.prediction_type == 'weather':
            email_body += f"""
- Location: {results.get('location', 'Unknown')}
- Current Temperature: {results.get('current_temp', 0)}°C
- Current Condition: {results.get('current_condition', 'Unknown')}
"""
        elif self.prediction_type == 'stock':
            email_body += f"""
- Stock Symbol: {results.get('symbol', 'N/A')}
- Current Price: ${results.get('current_price', 0):.2f}
- Predicted Price: ${results.get('predicted_price', 0):.2f}
- Change: {results.get('change_percent', 0):.2f}%
- Recommendation: {results.get('recommendation', 'N/A')}
"""
        elif self.prediction_type == 'sentiment':
            email_body += f"""
- Sentiment: {results.get('sentiment', 'Neutral')}
- Polarity Score: {results.get('polarity', 0):.3f}
- Confidence: {results.get('confidence', 0):.1f}%
"""
        else:
            email_body += f"\n{results.get('analysis', 'Prediction completed successfully.')}\n"
        
        email_body += f"""

VIEW FULL RESULTS:
You can view detailed results at: http://localhost:8000/results/{self.id}/

Best regards,
Serverless Prediction Team
"""
        
        return email_body.strip()
    
    def send_prediction_email(self):
        """Send email to user with prediction results"""
        from django.core.mail import send_mail
        from django.conf import settings
        
        # Generate email content
        email_body = self.generate_email_content()
        subject = f"Prediction Results - {self.subject}"
        
        # Store email details
        self.email_subject = subject
        self.email_body = email_body
        self.email_content = email_body 
        self.save()  # Save before sending email
        
        try:
            print(f"\n{'='*70}")
            print(f"📧 EMAIL TO BE SENT TO: {self.email}")
            print(f"{'='*70}")
                
            # In development mode, just print to console
            if settings.DEBUG:
                print(f"Subject: {subject}")
                print(f"{'-'*70}")
                print(email_body)
                print(f"{'='*70}\n")
                
                self.email_sent = True
                self.email_sent_at = timezone.now()
                self.save()
                
                return {
                    'success': True,
                    'message': f'Email would be sent to {self.email}',
                    'simulated': True,
                    'to': self.email,
                    'subject': subject
                }
            else:
                # In production, actually send the email
                send_mail(
                    subject=subject,
                    message=email_body,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[self.email],  # Send to user's email
                    fail_silently=False,
                )
                
                self.email_sent = True
                self.email_sent_at = timezone.now()
                self.save()
                
                return {
                    'success': True,
                    'message': f'Email sent to {self.email}',
                    'to': self.email
                }
                
        except Exception as e:
            print(f"[EMAIL ERROR] Failed to send email: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'to': self.email
            }

class TaskLog(models.Model):
    """Log for Lambda executions"""
    contact_message = models.ForeignKey(ContactMessage, on_delete=models.CASCADE, related_name='logs')
    execution_time = models.DateTimeField(auto_now_add=True)
    duration_ms = models.IntegerField()
    status = models.CharField(max_length=20)
    prediction_type = models.CharField(max_length=50, null=True, blank=True)
    lambda_function = models.CharField(max_length=100, default='unknown')
    memory_used = models.CharField(max_length=20, default='512MB') 
    log_data = models.JSONField()
    
    def __str__(self):
        return f"Log for {self.contact_message.subject}"