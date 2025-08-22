# Yes, by default signals run inside the same database transaction.
# If the main transaction is rolled back, then the signal’s changes will also be rolled back.

from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User

@receiver(post_save, sender=User)
def my_handler(sender, instance, **kwargs):
    print("Signal executed inside same transaction")

# If we do this:
try:
    with transaction.atomic():
        user = User.objects.create(username="testuser")
        raise Exception("rollback")
except:
    pass

# The User is not saved, and signal also does not persist any changes.
