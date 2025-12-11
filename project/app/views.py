from django.shortcuts import render
from .models import Student
from .models import Teacher
from .serializers import StudentSerializer
from .serializers import TeacherSerializer
from django.http import Http404
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework import viewsets
from rest_framework.throttling import UserRateThrottle,AnonRateThrottle

# Create your views here.
from rest_framework.authentication import  BasicAuthentication,SessionAuthentication
from rest_framework.permissions import IsAuthenticated  

class StudentViewSet(viewsets.ModelViewSet):
    """
    A simple ViewSet for viewing and editing accounts.
    """
    permission_classes = [IsAuthenticated]
  
    queryset = Student.objects.all()
    serializer_class =StudentSerializer 
    
    
class TeacherViewSet(viewsets.ModelViewSet):
    throttle_classes = [AnonRateThrottle]
    permission_classes = [IsAuthenticated]
  
    queryset = Teacher.objects.all()
    serializer_class =TeacherSerializer     
    