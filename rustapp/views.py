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
class NpcUpdate(APIView):
    
    def get(self,request,id):
            npc=Npc.objects.get(id=id)
            serializer=NpcSerializer(npc)
            return Response(serializer.data)
            
    def put(self,request,id):
        npc=Npc.objects.get(id=id)
        serializer=NpcSerializer(npc,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,id):
        npc=Npc.objects.get(id=id)
        npc.delete()
        return Response({"message":f"npc no.{id} dead"})