from django.urls import path
from .views import *

urlpatterns=[
    path("Player",PlayerListCreateAPIView.as_view()),
    path("Update/<int:pk>",UpdatePlayer.as_view()),
    path("Npcview",NpcAPIView.as_view()),
    path("NpcView/<int:id>/",NpcAPIView.as_view())
]