


# api_project/urls.py
from django.contrib import admin
from snippets import views
from django.urls import path, include

from rest_framework import routers, serializers, viewsets

# Routers provide an easy way of automatically determining the URL conf.
router = routers.DefaultRouter()
router.register('createsnippet', views.UserViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', include(router.urls)),
    # path('api-auth/', include('rest_framework.urls')), 
    #path('api/', include('snippets.urls')), # <-- API entry point
#   Provides a login/logout link in the DRF browsable API. DRF uses this session for SessionAuthentication.
    path('', include('snippets.urls')),  

]