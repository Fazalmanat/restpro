from rest_framework import serializers
from .models import *

class PlayerSerializer(serializers.ModelSerializer):
    class Meta:
        model=Player
        fields='__all__'

class NpcSerializer(serializers.ModelSerializer):
    class Meta:
        model=Npc
        fields='__all__'
        
class BossSerializer(serializers.ModelSerializer):
    class Meta:
        model=Boss
        fields='__all__'
        
class UserSerializer(serializers.Serializer):
    username=serializers.CharField()
    email=serializers.CharField()
    password=serializers.CharField(write_only=True,min_length=8)