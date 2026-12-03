from django.shortcuts import render
from rest_framework import generics
#from rest_framework.generics import ListCreateAPIView
from .models import *
from .serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated
from .permissions import *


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

class BossApiView(APIView):
    def get(self,request):
        boss=Boss.objects.all()
        serializer=BossSerializer(boss,many=True)
        return Response(serializer.data)
    def post(self,request):
        serializer=BossSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class BossUpdate(APIView):
    def get(self,request,uuid):
        boss=Boss.objects.get(uuid=uuid)
        serializer=BossSerializer(boss)
        return Response(serializer.data)
    def put(self,request,uuid):
        boss=Boss.objects.get(uuid=uuid)
        serializer=BossSerializer(boss,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    def delete(self,request,uuid):
        boss=Boss.objects.get(uuid=uuid)
        name=boss.name
        boss.delete()
        return Response({"message":f"{name} is defeated"})

class AdminRegisterAPIView(APIView):
    def post(self,request):
        serializer=UserSerializer(data=request.data)
        if serializer.is_valid():
            username=serializer.validated_data['username']
            email=serializer.validated_data['email']
            if User.objects.filter(username=username).exists():
                return Response({'message':f'username {username} already exists'},status=status.HTTP_400_BAD_REQUEST)
            if User.objects.filter(email=email).exists():
                return Response({'message':f'Email {email} already exists'},status=status.HTTP_400_BAD_REQUEST)
            
            User.objects.create_superuser(
                username=username,
                email=email,
                password=serializer.validated_data['password']
            )
            
            return Response({'message':'created'},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class StaffRegisterAPIView(APIView):
    def post(self,request):
        serializer=UserSerializer(data=request.data)
        if serializer.is_valid():
            username=serializer.validated_data['username']
            email=serializer.validated_data['email']
            if User.objects.filter(username=username).exists():
                return Response({'message':f'username {username} already exists'},status=status.HTTP_400_BAD_REQUEST)
            if User.objects.filter(email=email).exists():
                return Response({'message':f'Email {email} already exists'},status=status.HTTP_400_BAD_REQUEST)
            
            User.objects.create_user(
                username=username,
                email=email,
                password=serializer.validated_data['password'],
                is_staff=True
            )
            
            return Response({'message':'created'},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class UserRegisterAPIView(APIView):
    def post(self,request):
        serializer=UserSerializer(data=request.data)
        if serializer.is_valid():
            username=serializer.validated_data['username']
            email=serializer.validated_data['email']
            if User.objects.filter(username=username).exists():
                return Response({'message':f'username {username} already exists'},status=status.HTTP_400_BAD_REQUEST)
            if User.objects.filter(email=email).exists():
                return Response({'message':f'Email {email} already exists'},status=status.HTTP_400_BAD_REQUEST)
            
            User.objects.create_user(
                username=username,
                email=email,
                password=serializer.validated_data['password']
            )
            
            return Response({'message':'created'},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class AdminLoginAPIView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user =  authenticate(
            username = username,
            password = password
        )

        if user and user.is_superuser:
            refresh = RefreshToken.for_user(user)

            return Response({
                'message':'Admin login successfull',
                'refresh': str(refresh),
                'access':str(refresh.access_token)
            })

        return Response({
            'message':'invalid'
        },
        status = status.HTTP_401_UNAUTHORIZED)

class StaffLoginAPIView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user =  authenticate(
            username = username,
            password = password
        )

        if user and not user.is_superuser and user.is_staff:
        
            refresh = RefreshToken.for_user(user)

            return Response({
                'message':'Staff login successfull',
                'refresh': str(refresh),
                'access':str(refresh.access_token)
            })

        return Response({
            'message':'invalid'
        },
        status = status.HTTP_401_UNAUTHORIZED)

class UserLoginAPIView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user =  authenticate(
            username = username,
            password = password
        )

        if user and not user.is_superuser and not user.is_staff:
        
            refresh = RefreshToken.for_user(user)

            return Response({
                'message':'User login successfull',
                'refresh': str(refresh),
                'access':str(refresh.access_token)
            })

        return Response({
            'message':'invalid'
        },
        status = status.HTTP_401_UNAUTHORIZED)


class AdminDashboardAPIView(APIView):
    permission_classes = [IsAuthenticated,IsAdmin]

    def get(self, request):              
            return Response({
                'message':'welcome admin',
                'username':request.user.username
            })
        

class StaffDashboardAPIView(APIView):
    permission_classes = [IsAuthenticated,IsStaff]

    def get(self, request):
        
            return Response({
                'message':'welcome staff',
                'username':request.user.username
            })

class UserDashboardAPIView(APIView):
    permission_classes = [IsAuthenticated,IsUser]

    def get(self, request):
        
            return Response({
                'message':'welcome user',
                'username':request.user.username
            })