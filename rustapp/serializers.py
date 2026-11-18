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
        
