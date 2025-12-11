from django.contrib import admin
from .models import Snippet # Replace YourModelName with your actual model name
from rest_framework.authtoken.models import Token

admin.site.register(Token)
admin.site.register(Snippet)