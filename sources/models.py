from django.db import models
from django.conf import settings

from companies.models import Company

# Create your models here.

class Source(models.Model):
    name=models.CharField(max_length=200)
    url=models.URLField(max_length=500)
    company=models.ForeignKey(Company,on_delete=models.CASCADE, related_name='sources')
    added_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    tagged_companies=models.ManyToManyField(Company, blank=True, related_name='tagged_sources')

    class Meta:
        constraints=[
            models.UniqueConstraint(
                fields=['url','company'],
                name="unique_source_url_company"
            )
        ]

    def __str__(self):
        return self.name