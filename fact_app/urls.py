from django.urls import path
from .views import home

app_name = "fact_app"
urlpatterns = [
    path('', home, name="home"),
]
