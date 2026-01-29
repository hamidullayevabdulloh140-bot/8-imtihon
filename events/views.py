from rest_framework import generics, permissions
from rest_framework.exceptions import PermissionDenied
from .models import Event, Category
from .serializers import EventSerializer, CategorySerializer
from .permissions import IsOwnerOrReadOnly, IsVerifiedUser

class EventListCreateView(generics.ListCreateAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsVerifiedUser]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        # Filtrlash
        category = self.request.query_params.get('category')
        if category:
            queryset = queryset.filter(category_id=category)
        return queryset
    
    def perform_create(self, serializer):
        if not self.request.user.is_verified:
            raise PermissionDenied("User must be verified to create events")
        serializer.save(owner=self.request.user)

class EventRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

class CategoryListCreateView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    def perform_create(self, serializer):
        if self.request.user.is_authenticated and self.request.user.is_verified:
            serializer.save()
        else:
            raise PermissionDenied("Only verified users can create categories")
        