'''from django.db import models
from companies.models import Company
from django.conf import settings
# Create your models here.

class Subscriber(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    company=models.ForeignKey(Company,on_delete=models.PROTECT, related_name='subscribers')

    def __str__(self):
        return self.user.username
'''
from django.db import models
from django.conf import settings
from companies.models import Company


class Subscriber(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.EmailField()
    company = models.ForeignKey(
        Company,
        on_delete=models.PROTECT,
        related_name='subscribers'
    )

    def __str__(self):
        return self.user.username
