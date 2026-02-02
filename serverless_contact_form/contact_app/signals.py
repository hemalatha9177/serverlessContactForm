# contact_app/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import ContactMessage
import logging

logger = logging.getLogger(__name__)

@receiver(post_save, sender=ContactMessage)
def process_prediction_on_create(sender, instance, created, **kwargs):
    """
    Signal to automatically process predictions when a new ContactMessage is created.
    Simulates Lambda function trigger.
    """
    if created:
        try:
            logger.info(f"[SIGNAL] New prediction request created: {instance.id}")
            
            # Don't auto-process here - let the view handle it
            # This is just for logging purposes
            pass
            
        except Exception as e:
            logger.error(f"[SIGNAL] Error processing prediction: {e}")

# No signals needed for now since we're processing in the view
# This file is created to avoid the import error