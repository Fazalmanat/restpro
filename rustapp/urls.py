from django.urls import path
from .views import *

urlpatterns=[
    path("Player",PlayerListCreateAPIView.as_view()),
    path("Update/<int:pk>",UpdatePlayer.as_view()),
    path("Npcview",NpcAPIView.as_view()),
    path("NpcUpdate/<int:id>/",NpcUpdate.as_view()),
    path("BossView",BossApiView.as_view()),
    path("BossUpdate/<str:uuid>",BossUpdate.as_view()),
    path("AdminReg",AdminRegisterAPIView.as_view()),
    path("StaffReg",StaffRegisterAPIView.as_view()),
    path("UserReg",UserRegisterAPIView.as_view()),
    path("Adminlogin",AdminLoginAPIView.as_view()),
    path("AdminDash",AdminDashboardAPIView.as_view()),
    path("Stafflogin",StaffLoginAPIView.as_view()),
    path("StaffDash",StaffDashboardAPIView.as_view()),
    path("Userlogin",UserLoginAPIView.as_view()),
    path("UserDash",UserDashboardAPIView.as_view())
]