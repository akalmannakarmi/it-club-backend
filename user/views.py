from django.contrib.auth import get_user_model
from rest_framework.permissions import AllowAny
from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveAPIView

from .permissions import IsAdmin, IsAdminOrSelf
from .serializers import RegisterSerializer, UserBasicSerializer

User = get_user_model()


class RegisterView(CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer


class UserListView(ListAPIView):
    serializer_class = UserBasicSerializer
    permission_classes = [IsAdmin]

    def get_queryset(self):
        user = self.request.user

        # Admin → all users
        if user.groups.filter(name="Admin").exists():
            return User.objects.all()

        # Member → self only
        return User.objects.filter(id=user.id)


class UserDetailView(RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserBasicSerializer
    permission_classes = [IsAdminOrSelf]
