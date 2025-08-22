# Question 1: By default are django signals executed synchronously or asynchronously?

# By default, Django signals are executed synchronously.
# That means the signal handler runs immediately when the signal is sent, and Django will
# wait until the handler finishes before moving on.

from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User

@receiver(post_save, sender=User)
def my_handler(sender, instance, **kwargs):
    print("Signal started")
    import time
    time.sleep(5)  # just to show delay
    print("Signal finished")

