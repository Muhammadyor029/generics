from rest_framework import serializers
from .models import Film
class KinoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Film
        fields = '__all__'