from django.db import models
from companies.models import Company
from sources.models import Source
# Create your models here.

class Story(models.Model):

    title=models.CharField(max_length=500)
    url=models.URLField(max_length=500)
    body_text=models.TextField(blank=True)
    published_date=models.DateTimeField()
    source=models.ForeignKey(Source, on_delete=models.CASCADE, related_name='stories')
    company=models.ForeignKey(Company,on_delete=models.CASCADE, related_name='stories')
    tagged_companies=models.ManyToManyField(Company, blank=True, related_name='tagged_stories')

    class Meta:
        constraints=[
            models.UniqueConstraint(
                fields=['url','company'],
                name='unique_story_url_company'
            )
        ]

    def __str__(self):
        return self.title
    

    
