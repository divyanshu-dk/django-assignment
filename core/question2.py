# Yes, by default Django signals run in the same thread as the function that triggered them.
# So, if you are in the main thread, your signal handler will also run in the main thread.

import threading
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User

@receiver(post_save, sender=User)
def my_handler(sender, instance, **kwargs):
    print("Handler running in thread:", threading.current_thread().name)

# If we save a User, output will be something like:
# Handler running in thread: MainThread
