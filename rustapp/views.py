from django.shortcuts import render
from rest_framework import generics
#from rest_framework.generics import ListCreateAPIView
from .models import *
from .serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


# Create your views here.
class PlayerListCreateAPIView(generics.ListCreateAPIView):
    queryset=Player.objects.all()
    serializer_class=PlayerSerializer
    
class UpdatePlayer(generics.RetrieveUpdateDestroyAPIView):
    queryset=Player.objects.all()
    serializer_class=PlayerSerializer
    
class NpcAPIView(APIView):
    def get(self,request):
        npc=Npc.objects.all()
        serializer=NpcSerializer(npc,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer=NpcSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status.HTTP_201_CREATED)
        return Response(serializer.errors,status.HTTP_400_BAD_REQUEST)
    
    def put(self,request,**kwargs):
        npc=Npc.objects.get(id=kwargs.get("id"))
        serializer=NpcSerializer(npc,request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)