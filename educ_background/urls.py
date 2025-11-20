from django.urls import path
from . import views

urlpatterns = [
  path('modelform/', views.input_form, name = "modelform")
]
