from django.shortcuts import render
from .models import Game
from .serializers import GameSerializer
from rest_framework import viewsets
# Create your views here.
class GamesViewSet(viewsets.ModelViewSet):
    queryset = Game.objects.all()
    serializer_class = GameSerializer
    
    