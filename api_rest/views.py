from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import User
from .serializers import UserSerializer

import json

@api_view(['GET'])
def get_users (request):
    
    if request.method == 'GET':
        users = User.objects.all()

        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)

    return Response(status=status.HTTP_404_NOT_FOUND)




# def databaseEmDjang():
#     data = User.objects.get(pk='isa') #OBJECT
#     data = User.objects.filter(user_age='20') #QUERYSET
#     data = User.objects.exclude(user) #Ele vai me retornar o contrário do que eu inserir como parametro, ser eu colocar user_age = '25' ele vai me retornar os que não tem 25 #QUERYSET

#     data.save()
#     data.delete()