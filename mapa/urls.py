from django.urls import path
from .import views

app_name = "mapa"

urlpatterns = [
    # /map/
    path('', views.index,name="inicio"),

]