from django.urls import path
from . import views
urlpatterns = [
    path('',views.GamesViewSet.as_view({'post':'list'}))
]
