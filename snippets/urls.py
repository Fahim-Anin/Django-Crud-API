# snippets/urls.py
from django.urls import path
from snippets import views
from rest_framework import routers, serializers, viewsets
from rest_framework.authtoken.views import obtain_auth_token
# # Routers provide an easy way of automatically determining the URL conf.
# router = routers.DefaultRouter()
# router.register('createsnippet', views.UserViewSet)

urlpatterns = [
    # Matches /api/snippets/
    # path('snippets', views.snippet_list), 
    # # Matches /api/snippets/1/ (where 1 is the primary key)
    # path('snippets/<int:pk>', views.snippet_detail),
    # path("snippets", views.snippet_list.as_view()),
    # path("snippets/<int:pk>/", views.snippet_detail.as_view()),
    path('api-token-auth/', obtain_auth_token),
]