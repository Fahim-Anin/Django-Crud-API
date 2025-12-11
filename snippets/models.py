# snippets/models.py
from django.db import models

class Snippet(models.Model):
    title = models.CharField(max_length=100, blank=True, default='')
    code = models.TextField()
    linenos = models.BooleanField(default=False)
    language = models.CharField(max_length=100, default='python')
    style = models.CharField(max_length=100, default='friendly')
    from django.contrib.auth.models import User

    # class Meta:
    #     ordering = ['created'] # Order by creation time
    
    owner = models.ForeignKey(User, related_name='snippets', on_delete=models.CASCADE, null=True, blank=True)
    #ForeignKey links the snippet to the user who created it.
    def __str__(self):
        return self.title