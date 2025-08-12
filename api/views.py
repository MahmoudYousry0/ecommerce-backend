# from django.shortcuts import render
from rest_framework import viewsets,status
from .models import Product
from .serializers import ProductSerializer
from django.http import HttpResponse 
from rest_framework.response import Response
from .serializers import RegisterSerializer
from rest_framework.views import APIView

def home(_request):
    return HttpResponse("<h1>مرحبا بك في الـ Backend</h1>")


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class RegisterView(APIView):
    serializer_class = RegisterSerializer

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)