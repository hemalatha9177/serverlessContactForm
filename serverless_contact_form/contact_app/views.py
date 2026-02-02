from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from .models import ContactMessage, TaskLog
from .forms import ContactForm, CustomUserCreationForm, CustomAuthenticationForm, QuickPredictForm
import json
import time
from datetime import datetime

# Authentication Views
def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, '🎉 Registration successful! Welcome to Serverless Predictions.')
            return redirect('dashboard')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'registration/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'👋 Welcome back, {username}!')
                next_url = request.GET.get('next', 'dashboard')
                return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = CustomAuthenticationForm()
    
    return render(request, 'registration/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('login')

# Main Application Views
@login_required
def dashboard(request):
    """Main dashboard showing predictions and statistics"""
    user_messages = ContactMessage.objects.filter(user=request.user).order_by('-created_at')
    
    # Statistics
    total_count = user_messages.count()
    completed_count = user_messages.filter(status='completed').count()
    pending_count = user_messages.filter(status='pending').count()
    
    # Group by prediction type
    type_stats = {}
    for message in user_messages:
        pred_type = message.get_prediction_type_display() or 'General'
        type_stats[pred_type] = type_stats.get(pred_type, 0) + 1
    
    # Recent predictions
    recent_predictions = user_messages[:5]
    
    # Email statistics
    emails_sent = user_messages.filter(email_sent=True).count()
    
    return render(request, 'contact/dashboard.html', {
        'total_predictions': total_count,
        'completed_predictions': completed_count,
        'pending_predictions': pending_count,
        'emails_sent': emails_sent,
        'type_stats': type_stats,
        'recent_predictions': recent_predictions,
        'user': request.user
    })

@login_required
def contact_form(request):
    """Main prediction form - simulates API Gateway endpoint"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            try:
                # Simulate API Gateway receiving request
                print(f"[API GATEWAY] Received prediction request from {request.user.username}")
                
                # Create message object
                contact_message = form.save(commit=False)
                contact_message.user = request.user
                
                # Use logged-in user's email if not provided
                if not contact_message.email:
                    contact_message.email = request.user.email
                
                # Save to database (simulates storing in RDS)
                contact_message.save()
                print(f"[API GATEWAY] Request stored in database with ID: {contact_message.id}")
                
                # Simulate Lambda invocation (async in real scenario)
                print(f"[API GATEWAY] Invoking Lambda function for prediction...")
                
                # Start processing timer
                start_time = time.time()
                
                # Process the message (Lambda simulation)
                lambda_response = contact_message.simulate_lambda_processing()
                processing_time = time.time() - start_time
                
                # Log the Lambda execution
                TaskLog.objects.create(
                    contact_message=contact_message,
                    duration_ms=int(processing_time * 1000),
                    status=contact_message.status,
                    prediction_type=contact_message.prediction_type,
                    lambda_function=f'predict-{contact_message.prediction_type or "custom"}',
                    memory_used='512MB',
                    log_data={
                        'invocation_type': 'RequestResponse',
                        'api_gateway_request_id': f'api-req-{contact_message.id}',
                        'lambda_execution_id': f'lambda-exec-{datetime.now().timestamp()}',
                        'processing_time_ms': int(processing_time * 1000),
                        'memory_used_mb': 128,
                        'response_size_bytes': len(json.dumps(lambda_response)),
                        'response': lambda_response
                    }
                )
                
                print(f"[LAMBDA] Function completed in {processing_time:.3f}s")
                
                # Send email with results (simulates SES)
                print(f"[SES] Sending prediction results to {contact_message.email}")
                email_result = contact_message.send_prediction_email()
                
                if email_result.get('success'):
                    print(f"[SES] Email sent successfully to {contact_message.email}")
                    
                    # Show success message
                    messages.success(request, 
                        f'✅ Prediction completed! Results have been sent to {contact_message.email} '
                        f'and are available in your dashboard.'
                    )
                else:
                    messages.warning(request,
                        f'⚠️ Prediction completed but email failed to send. '
                        f'Results are available in your dashboard.'
                    )
                
                # Redirect to results page
                return redirect('results', message_id=contact_message.id)
                
            except Exception as e:
                print(f"[ERROR] Prediction failed: {e}")
                messages.error(request, f'❌ Prediction failed: {str(e)}')
                return render(request, 'contact/contact_form.html', {'form': form})
    else:
        # Pre-fill form with user data
        initial_data = {
            'name': request.user.get_full_name() or request.user.username,
            'email': request.user.email
        }
        form = ContactForm(initial=initial_data)
    
    # Example predictions for guidance
    prediction_examples = [
        {
            'type': '📈 Sales Prediction',
            'example': 'Predict Q4 sales: Last 3 months were $120K, $135K, $128K. Expecting holiday boost.',
            'input_template': 'Sales data: [comma separated numbers], Time period: [quarter/month]'
        },
        {
            'type': '🌤️ Weather Forecast',
            'example': 'What will be the weather in London next week? Planning outdoor events.',
            'input_template': 'Location: [city], Date: [specific date or range]'
        },
        {
            'type': '💹 Stock Prediction',
            'example': 'Predict AAPL stock price for next month. Current price $175.',
            'input_template': 'Stock symbol: [AAPL/GOOGL/etc], Time horizon: [days/weeks/months]'
        },
        {
            'type': '😊 Sentiment Analysis',
            'example': 'Analyze customer feedback: "Product is great but delivery was slow and customer service needs improvement."',
            'input_template': 'Text to analyze: [paste text here]'
        },
        {
            'type': '💰 Price Estimation',
            'example': 'Estimate house price: 3 bedrooms, 2000 sqft, good condition, in suburban area.',
            'input_template': 'Features: [list features], Condition: [new/used/good/etc]'
        },
    ]
    
    return render(request, 'contact/contact_form.html', {
        'form': form,
        'prediction_examples': prediction_examples,
        'user_email': request.user.email
    })

@login_required
def results(request, message_id):
    """Display prediction results from Lambda function"""
    contact_message = get_object_or_404(ContactMessage, id=message_id, user=request.user)
    task_logs = TaskLog.objects.filter(contact_message=contact_message).order_by('-execution_time')
    
    # Get response data
    response_data = contact_message.response_data or {}
    results_data = response_data.get('results', {})
    
    # Prepare data for visualization
    visualization_data = None
    if contact_message.prediction_type == 'sales':
        visualization_data = {
            'type': 'line',
            'labels': ['Historical Avg', 'Predicted'],
            'datasets': [{
                'label': 'Sales ($)',
                'data': [
                    results_data.get('current_period_sales', 0),
                    results_data.get('predicted_sales', 0)
                ],
                'borderColor': 'rgba(75, 192, 192, 1)',
                'backgroundColor': 'rgba(75, 192, 192, 0.2)'
            }]
        }
    elif contact_message.prediction_type == 'weather':
        forecast = results_data.get('forecast', [])
        if forecast:
            visualization_data = {
                'type': 'line',
                'labels': [day['day'][:3] for day in forecast],
                'datasets': [{
                    'label': 'Temperature (°C)',
                    'data': [day['temperature'] for day in forecast],
                    'borderColor': 'rgba(255, 99, 132, 1)',
                    'backgroundColor': 'rgba(255, 99, 132, 0.2)'
                }]
            }
    elif contact_message.prediction_type == 'stock':
        visualization_data = {
            'type': 'bar',
            'labels': ['Current', 'Predicted Low', 'Predicted High'],
            'datasets': [{
                'label': 'Price ($)',
                'data': [
                    results_data.get('current_price', 0),
                    results_data.get('confidence_interval', [0, 0])[0],
                    results_data.get('confidence_interval', [0, 0])[1]
                ],
                'backgroundColor': [
                    'rgba(54, 162, 235, 0.6)',
                    'rgba(255, 206, 86, 0.6)',
                    'rgba(75, 192, 192, 0.6)'
                ]
            }]
        }
    
    return render(request, 'contact/results.html', {
        'message': contact_message,
        'task_logs': task_logs,
        'response_data': response_data,
        'results': results_data,
        'visualization_data': json.dumps(visualization_data) if visualization_data else None,
        'prediction_type_display': contact_message.get_prediction_type_display(),
        'email_sent': contact_message.email_sent,
        'email_sent_at': contact_message.email_sent_at,
        'email_preview': contact_message.email_content[:300] + '...' if contact_message.email_content else None
    })

@login_required
def prediction_history(request):
    """View all prediction history"""
    predictions = ContactMessage.objects.filter(user=request.user).order_by('-created_at')
    
    # Filter by type if specified
    prediction_type = request.GET.get('type', '')
    if prediction_type:
        predictions = predictions.filter(prediction_type=prediction_type)
    
    # Statistics
    type_counts = {}
    status_counts = {}
    
    for pred in ContactMessage.objects.filter(user=request.user):
        # Type counts
        pred_type = pred.get_prediction_type_display() or 'General'
        type_counts[pred_type] = type_counts.get(pred_type, 0) + 1
        
        # Status counts
        status_counts[pred.status] = status_counts.get(pred.status, 0) + 1
    
    return render(request, 'contact/history.html', {
        'predictions': predictions,
        'type_counts': type_counts,
        'status_counts': status_counts,
        'selected_type': prediction_type,
        'total_count': predictions.count()
    })

@login_required
def quick_predict(request):
    """Quick prediction without full form"""
    if request.method == 'POST':
        form = QuickPredictForm(request.POST)
        if form.is_valid():
            # Create a temporary contact message
            contact_message = ContactMessage(
                user=request.user,
                name=request.user.get_full_name() or request.user.username,
                email=request.user.email,
                subject=f"Quick Prediction: {form.cleaned_data['prediction_type']}",
                message=form.cleaned_data['query'],
                prediction_type=form.cleaned_data['prediction_type']
            )
            
            # Process the prediction
            response = contact_message.simulate_lambda_processing()
            
            # Send email
            email_result = contact_message.send_prediction_email()
            
            if email_result.get('success'):
                messages.success(request, 
                    f'✅ Quick prediction completed! Results sent to {contact_message.email}'
                )
            else:
                messages.warning(request, '⚠️ Prediction completed but email failed to send.')
            
            return redirect('results', message_id=contact_message.id)
    else:
        form = QuickPredictForm()
    
    return render(request, 'contact/quick_predict.html', {'form': form})

# API Endpoints (simulating Lambda direct access)
@login_required
@csrf_exempt
def api_predict(request):
    """API endpoint for predictions (simulates direct Lambda invocation)"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            # Validate required fields
            required_fields = ['query', 'prediction_type']
            for field in required_fields:
                if field not in data:
                    return JsonResponse({
                        'status': 'error',
                        'message': f'Missing required field: {field}'
                    }, status=400)
            
            # Create prediction
            contact_message = ContactMessage(
                user=request.user,
                name=request.user.get_full_name() or request.user.username,
                email=request.user.email,
                subject=f"API Prediction: {data['prediction_type']}",
                message=data['query'],
                prediction_type=data['prediction_type']
            )
            
            # Process
            start_time = time.time()
            response = contact_message.simulate_lambda_processing()
            processing_time = time.time() - start_time
            
            # Send email
            email_result = contact_message.send_prediction_email()
            
            return JsonResponse({
                'status': 'success',
                'message': 'Prediction completed successfully',
                'data': {
                    'prediction_id': contact_message.id,
                    'prediction_type': contact_message.prediction_type,
                    'results': response.get('results', {}),
                    'processing_time_ms': int(processing_time * 1000),
                    'email_sent': email_result.get('success', False),
                    'email_address': contact_message.email,
                    'view_url': f'/results/{contact_message.id}/'
                }
            })
            
        except json.JSONDecodeError:
            return JsonResponse({
                'status': 'error',
                'message': 'Invalid JSON format'
            }, status=400)
        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': str(e)
            }, status=500)
    
    return JsonResponse({
        'status': 'error',
        'message': 'Method not allowed'
    }, status=405)

@login_required
def resend_email(request, message_id):
    """Resend prediction email"""
    contact_message = get_object_or_404(ContactMessage, id=message_id, user=request.user)
    
    try:
        email_result = contact_message.send_prediction_email()
        
        if email_result.get('success'):
            messages.success(request, f'✅ Email resent successfully to {contact_message.email}')
        else:
            messages.error(request, f'❌ Failed to resend email: {email_result.get("error", "Unknown error")}')
    
    except Exception as e:
        messages.error(request, f'❌ Error: {str(e)}')
    
    return redirect('results', message_id=message_id)

@login_required
def delete_prediction(request, message_id):
    """Delete a prediction"""
    contact_message = get_object_or_404(ContactMessage, id=message_id, user=request.user)
    
    if request.method == 'POST':
        contact_message.delete()
        messages.success(request, '✅ Prediction deleted successfully')
        return redirect('history')
    
    return render(request, 'contact/confirm_delete.html', {'message': contact_message})




