from rest_framework import serializers
from .models import User, RecognitionLog

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
       from rest_framework import serializers
from .models import User, RecognitionLog

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'
        read_only_fields = ['id', 'encoding_vector']

class RecognitionLogSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = RecognitionLog
        fields = '__all__' fields = '__all__'
        read_only_fields = ['id', 'encoding_vector']

class RecognitionLogSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = RecognitionLog
        fields = '__all__'