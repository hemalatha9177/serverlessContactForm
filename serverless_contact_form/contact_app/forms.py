from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import ContactMessage

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Email address'
        })
    )
    
    class Meta:
        model = UserCreationForm.Meta.model
        fields = ('username', 'email', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Username'})
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Password'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Confirm Password'})

class CustomAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Username'})
        self.fields['password'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Password'})

class ContactForm(forms.ModelForm):
    PREDICTION_CHOICES = [
        ('', '-- Auto-detect from text --'),
        ('sales', 'Sales Prediction'),
        ('weather', 'Weather Forecast'),
        ('stock', 'Stock Prediction'),
        ('sentiment', 'Sentiment Analysis'),
        ('price', 'Price Estimation'),
        ('demand', 'Demand Forecasting'),
        ('health', 'Health Risk Assessment'),
        ('loan', 'Loan Approval Prediction'),
    ]
    
    prediction_type = forms.ChoiceField(
        choices=PREDICTION_CHOICES,
        required=False,
        widget=forms.Select(attrs={
            'class': 'form-control',
            'id': 'prediction-type'
        }),
        help_text="Select prediction type or let us auto-detect from your text"
    )
    
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message', 'prediction_type']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your full name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your.email@example.com'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Brief subject of your prediction'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Describe what you want to predict...'
            }),
        }
        help_texts = {
            'message': 'Be specific for better predictions.',
        }
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email:
            raise forms.ValidationError("Email is required to send prediction results")
        return email
    
    def clean(self):
        cleaned_data = super().clean()
        prediction_type = cleaned_data.get('prediction_type')
        message = cleaned_data.get('message', '').lower()
        
        # Auto-detect if not specified
        if not prediction_type and message:
            detection_map = {
                'sales': ['sales', 'revenue', 'profit'],
                'weather': ['weather', 'temperature', 'forecast'],
                'stock': ['stock', 'market', 'investment'],
                'sentiment': ['sentiment', 'opinion', 'review'],
                'price': ['price', 'cost', 'value'],
                'demand': ['demand', 'supply', 'inventory'],
                'health': ['health', 'medical', 'risk'],
                'loan': ['loan', 'credit', 'mortgage']
            }
            
            for pred_type, keywords in detection_map.items():
                if any(keyword in message for keyword in keywords):
                    cleaned_data['prediction_type'] = pred_type
                    break
        
        return cleaned_data

class QuickPredictForm(forms.Form):
    """Form for quick predictions"""
    query = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Ask anything for prediction...'
        }),
        max_length=500
    )
    
    prediction_type = forms.ChoiceField(
        choices=[('sales', 'Sales'), ('weather', 'Weather'), ('stock', 'Stock'), ('sentiment', 'Sentiment')],
        widget=forms.Select(attrs={'class': 'form-control'})
    )