from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    
    # Main Application
    path('dashboard/', views.dashboard, name='dashboard'),
    path('predict/', views.contact_form, name='predict'),
    path('quick-predict/', views.quick_predict, name='quick_predict'),
    path('results/<int:message_id>/', views.results, name='results'),
    path('history/', views.prediction_history, name='history'),
    
    # Actions
    path('resend-email/<int:message_id>/', views.resend_email, name='resend_email'),
    path('delete/<int:message_id>/', views.delete_prediction, name='delete_prediction'),
    
    # API Endpoints
    path('api/predict/', views.api_predict, name='api_predict'),

]