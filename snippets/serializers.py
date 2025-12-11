# snippets/serializers.py
from rest_framework import serializers
from .models import Snippet

class SnippetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Snippet
        # These are the fields that will be included in the JSON representation
        fields = ['id', 'title', 'code', 'linenos', 'language', 'style']