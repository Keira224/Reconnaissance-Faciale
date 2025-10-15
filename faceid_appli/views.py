import io
import numpy as np
from django.core.files.base import ContentFile
from rest_framework import generics, permissions, status, views
from rest_framework.response import Response
from .models import User, RecognitionLog
from .serializers import UserSerializer, RecognitionLogSerializer
from .permissions import IsAdminOrReadOnly

import face_recognition
from PIL import Image

class UserRegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        image_file = self.request.FILES.get('photo')
        image = face_recognition.load_image_file(image_file)
        encodings = face_recognition.face_encodings(image)
        if len(encodings) != 1:
            raise serializers.ValidationError("Aucun visage ou plusieurs visages détectés.")
        encoding_vector = encodings[0].tobytes()

        # Check for duplicate face
        for user in User.objects.all():
            existing_encoding = np.frombuffer(user.encoding_vector, dtype=np.float64)
            matches = face_recognition.compare_faces([existing_encoding], encodings[0])
            if matches[0]:
                raise serializers.ValidationError("Un utilisateur avec ce visage existe déjà.")

        serializer.save(encoding_vector=encoding_vector)

class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated, permissions.IsAdminUser]

class RecognitionView(views.APIView):
    permission_classes = [permissions.AllowAny]
    def post(self, request):
        image_file = request.FILES.get('image')
        image = face_recognition.load_image_file(image_file)
        encodings = face_recognition.face_encodings(image)
        if not encodings:
            return Response({'message': 'Aucun visage détecté.'}, status=400)
        input_encoding = encodings[0]
        users = User.objects.all()
        for user in users:
            known_encoding = np.frombuffer(user.encoding_vector, dtype=np.float64)
            matches = face_recognition.compare_faces([known_encoding], input_encoding)
            if matches[0]:
                # Log recognition
                RecognitionLog.objects.create(
                    user=user,
                    resultat="reconnu",
                    image_capture=image_file
                )
                return Response(UserSerializer(user).data)
        RecognitionLog.objects.create(
            user=None,
            resultat="inconnu",
            image_capture=image_file
        )
        return Response({'message': 'Utilisateur inconnu.'}, status=404)

class RecognitionLogListView(generics.ListAPIView):
    queryset = RecognitionLog.objects.all().order_by('-date_heure')
    serializer_class = RecognitionLogSerializer
    permission_classes = [permissions.IsAuthenticated, permissions.IsAdminUser]