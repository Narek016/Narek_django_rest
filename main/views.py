from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def api_home(request):
    data = {
        'message': 'Welcome to Django REST Framework!',
        'status': 'success'
    }

    return Response(data)
