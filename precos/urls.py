from django.urls import path
from . import views

urlpatterns = [
    path('precos/', views.precos_view),
]