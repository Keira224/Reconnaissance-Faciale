import os
from django.conf import settings
from rest_framework.views import APIView 
from rest_framework.response import Response
from rest_framework import status

from .serializers import RecognizeAPISerializer
from .utils import recognizer as rec


class RecognizeAPIView(APIView):
    """
    API View pour la reconnaissance faciale.
    Accepte une requête POST avec une image.
    """

    def post(self, request, *args, **kwargs):
        serializer = RecognizeAPISerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        image = serializer.validated_data['image']

        # Sauvegarder l'image temporairement pour la traiter
        tmp_path = os.path.join(settings.MEDIA_ROOT, 'tmp_upload')
        os.makedirs(tmp_path, exist_ok=True)
        fp = os.path.join(tmp_path, image.name)
        with open(fp, 'wb+') as dest:
            for chunk in image.chunks():
                dest.write(chunk)

        # Charger le modèle pré-entraîné
        recognizer, label_map = rec.load_trained_model()

        if recognizer is None:
            return Response(
                {"error": "Le modèle n'a pas été entraîné. Veuillez l'entraîner d'abord."},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )

        # Effectuer la reconnaissance
        name, confidence = rec.recognize_image(recognizer, label_map, fp)

        # Supprimer l'image temporaire
        os.remove(fp)

        return Response({"name": name, "confidence": confidence}, status=status.HTTP_200_OK)