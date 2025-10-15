# from rest_framework import serializers
# from .models import User, RecognitionLog

# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = '__all__'
#         read_only_fields = ['id', 'encoding_vector']

# class RecognitionLogSerializer(serializers.ModelSerializer):
#     user = UserSerializer(read_only=True)
#     class Meta:
#         model = RecognitionLog
#         fields = '__all__'

from rest_framework import permissions

class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Permission personnalisée : seuls les admins peuvent modifier les données,
    les autres peuvent seulement lire.
    """
    def has_permission(self, request, view):
        # Lecture autorisée pour tout le monde
        if request.method in permissions.SAFE_METHODS:
            return True
        # Écriture réservée aux administrateurs
        return request.user and request.user.is_staff
