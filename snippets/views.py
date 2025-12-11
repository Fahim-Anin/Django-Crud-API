# snippets/views.py
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from snippets.models import Snippet
from snippets.serializers import SnippetSerializer
from rest_framework.views import APIView
from rest_framework import mixins
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework import  viewsets
from rest_framework.authentication import TokenAuthentication
# Handles GET (list all) and POST (create new)
# @api_view(['GET', 'POST'])

# class snippet_list(APIView):
#     def get(self, request, format=None):
#             snippets = Snippet.objects.all()
#             #print(snippets)

#             serializer = SnippetSerializer(snippets, many=True)
#             #print(serializer.data)
#             return Response(serializer.data)

#     def post(self, request, format = None):   
#         # Deserialization and Validation happens here
#         serializer = SnippetSerializer(data=request.data)
#         if serializer.is_valid():
#             # If valid, serializer.save() calls the Model's ORM save method
#             print(serializer)
#             serializer.save()
#             # Returns the created object data with a 201 (Created) status
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



#Using Mixins
# class snippet_list(
#     mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
#     queryset = Snippet.objects.all()
#     serializer_class = SnippetSerializer

#     def get(self, request, *args, **kwargs):
#         return self.list(request, *args, **kwargs)

#     def post(self, request, *args, **kwargs):
#         return self.create(request, *args, **kwargs)

# Handles GET (detail), PUT (update), and DELETE (destroy)
# @api_view(['GET', 'PUT', 'DELETE'])
# class snippet_detail(APIView):
#     def get_object(self,pk):
#         try:
#             return Snippet.objects.get(pk=pk)
#         except Snippet.DoesNotExist:
#             return Response(status=status.HTTP_404_NOT_FOUND)

#     def get(self, request,pk, format=None):
#         # print(snippet)
#         # serializer = SnippetSerializer(snippet)
#         snippet = self.get_object(pk)
#         print(snippet)
#         serializer = SnippetSerializer(snippet)
#         print(serializer.data)
#         return Response(serializer.data)

#     # elif request.method == 'PUT':
#     def put(self, request, pk, format=None):    
#         # Update/Deserialization happens here: pass the existing instance and new data
#         snippet = self.get_object(pk)
        
#         serializer = SnippetSerializer(snippet, data=request.data)
#         if serializer.is_valid():
#             serializer.save() # Updates the existing Model instance
#             print(serializer.data)
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     # elif request.method == 'DELETE':
#     def delete(self, request, pk, format=None):
#         snippet = self.get_object(pk)
#         snippet.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

#Using Mixins
# class snippet_detail(
#     mixins.RetrieveModelMixin,
#     mixins.UpdateModelMixin,
#     mixins.DestroyModelMixin,
#     generics.GenericAPIView,
# ):
#     queryset = Snippet.objects.all()
#     serializer_class = SnippetSerializer

#     def get(self, request, *args, **kwargs):
#         return self.retrieve(request, *args, **kwargs)

#     def put(self, request, *args, **kwargs):
#         return self.update(request, *args, **kwargs)

#     def delete(self, request, *args, **kwargs):
#         return self.destroy(request, *args, **kwargs)


#Using modelViewSet
class UserViewSet(viewsets.ModelViewSet):
    queryset = Snippet.objects.all()
    serializer_class = SnippetSerializer
    authentication_classes = [TokenAuthentication]  # Use token auth
    permission_classes = [IsAuthenticated]  # Only logged-in users