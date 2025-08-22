from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from .utils import Rectangle

def rectangle_view(request):
    rect = Rectangle(10, 5)
    data = [item for item in rect]
    return JsonResponse({"rectangle": data})
