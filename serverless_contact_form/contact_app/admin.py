# contact_app/admin.py - Complete working version
from django.contrib import admin
from django.utils.html import format_html
from .models import ContactMessage, TaskLog

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'user_email', 'subject_truncated', 'prediction_type_display', 'status_badge', 'created_short', 'email_sent_badge')
    list_filter = ('status', 'prediction_type', 'email_sent', 'created_at')
    search_fields = ('subject', 'message', 'user__username', 'email', 'name')
    readonly_fields = ('user', 'name', 'email', 'subject', 'message', 'prediction_type', 
                      'input_data_display', 'response_data_display', 'email_details', 
                      'created_at', 'processed_at', 'email_sent_at')
    list_per_page = 20
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'name', 'email', 'subject', 'prediction_type', 'message')
        }),
        ('Status & Processing', {
            'fields': ('status', 'created_at', 'processed_at')
        }),
        ('Input Data', {
            'fields': ('input_data_display',)
        }),
        ('Prediction Results', {
            'fields': ('response_data_display',)
        }),
        ('Email Information', {
            'fields': ('email_details', 'email_sent', 'email_sent_at')
        }),
    )
    
    def user_email(self, obj):
        return obj.user.email if obj.user else '-'
    user_email.short_description = 'User Email'
    
    def subject_truncated(self, obj):
        return obj.subject[:50] + '...' if len(obj.subject) > 50 else obj.subject
    subject_truncated.short_description = 'Subject'
    
    def prediction_type_display(self, obj):
        return obj.get_prediction_type_display()
    prediction_type_display.short_description = 'Type'
    
    def status_badge(self, obj):
        color = {
            'pending': 'gray',
            'processing': 'blue',
            'completed': 'green',
            'failed': 'red'
        }.get(obj.status, 'gray')
        return format_html(
            '<span style="background: {}; color: white; padding: 2px 8px; border-radius: 10px;">{}</span>',
            color, obj.status.upper()
        )
    status_badge.short_description = 'Status'
    status_badge.admin_order_field = 'status'
    
    def created_short(self, obj):
        return obj.created_at.strftime('%Y-%m-%d')
    created_short.short_description = 'Created'
    created_short.admin_order_field = 'created_at'
    
    def email_sent_badge(self, obj):
        if obj.email_sent:
            return format_html(
                '<span style="background: green; color: white; padding: 2px 8px; border-radius: 10px;">✓ SENT</span>'
            )
        return format_html(
            '<span style="background: orange; color: white; padding: 2px 8px; border-radius: 10px;">PENDING</span>'
        )
    email_sent_badge.short_description = 'Email'
    
    def input_data_display(self, obj):
        if obj.input_data:
            import json
            return format_html('<pre>{}</pre>', json.dumps(obj.input_data, indent=2))
        return '-'
    input_data_display.short_description = 'Input Data'
    
    def response_data_display(self, obj):
        if obj.response_data:
            import json
            return format_html('<pre>{}</pre>', json.dumps(obj.response_data, indent=2))
        return '-'
    response_data_display.short_description = 'Response Data'
    
    def email_details(self, obj):
        if obj.email_sent:
            return format_html(
                '''
                <div style="background: #f5f5f5; padding: 10px; border-radius: 5px;">
                    <strong>Subject:</strong> {}<br>
                    <strong>To:</strong> {}<br>
                    <strong>Sent:</strong> {}<br>
                    <strong>Body Preview:</strong><br>
                    <div style="max-height: 200px; overflow-y: auto; background: white; padding: 10px; border: 1px solid #ddd; margin-top: 5px;">
                        {}
                    </div>
                </div>
                ''',
                obj.email_subject or '-',
                obj.email,
                obj.email_sent_at.strftime('%Y-%m-%d %H:%M:%S') if obj.email_sent_at else '-',
                (obj.email_body or '')[:500] + ('...' if len(obj.email_body or '') > 500 else '')
            )
        return 'Email not sent yet'
    email_details.short_description = 'Email Details'
    
    def has_add_permission(self, request):
        return False  # Prevent adding from admin - only via frontend

@admin.register(TaskLog)
class TaskLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'message_subject', 'lambda_function', 'duration_display', 'status_badge', 'execution_time_short')
    list_filter = ('status', 'lambda_function', 'execution_time')
    search_fields = ('contact_message__subject', 'lambda_function')
    readonly_fields = ('execution_time', 'log_data_display')
    list_per_page = 20
    
    def message_subject(self, obj):
        return obj.contact_message.subject[:50] + '...' if len(obj.contact_message.subject) > 50 else obj.contact_message.subject
    message_subject.short_description = 'Message'
    message_subject.admin_order_field = 'contact_message__subject'
    
    def duration_display(self, obj):
        return f"{obj.duration_ms}ms"
    duration_display.short_description = 'Duration'
    duration_display.admin_order_field = 'duration_ms'
    
    def status_badge(self, obj):
        color = 'green' if obj.status == 'completed' else 'orange' if obj.status == 'processing' else 'red'
        return format_html(
            '<span style="background: {}; color: white; padding: 2px 8px; border-radius: 10px;">{}</span>',
            color, obj.status.upper()
        )
    status_badge.short_description = 'Status'
    
    def execution_time_short(self, obj):
        return obj.execution_time.strftime('%H:%M:%S')
    execution_time_short.short_description = 'Time'
    execution_time_short.admin_order_field = 'execution_time'
    
    def log_data_display(self, obj):
        if obj.log_data:
            import json
            return format_html('<pre>{}</pre>', json.dumps(obj.log_data, indent=2))
        return '-'
    log_data_display.short_description = 'Log Data'
    
    def has_add_permission(self, request):
        return False  # Logs are created automatically