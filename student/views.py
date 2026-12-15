from django.shortcuts import render

# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response

from rest_framework.authentication import BasicAuthentication, SessionAuthentication, TokenAuthentication

from rest_framework.permissions import IsAdminUser, IsAuthenticated, AllowAny, IsAuthenticatedOrReadOnly

from rest_framework_simplejwt.authentication import JWTAuthentication

from .models import Student
from .serializers import StudentSerializer,ProfileSerializer
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User


# Create your views here.

class StudentListCreateView(APIView):

    serializer_class = StudentSerializer

    # authentication_classes = [BasicAuthentication]
    authentication_classes = [TokenAuthentication]

    def get_permissions(self):
        permissions = [IsAuthenticated]
        return [permission() for permission in permissions]
    def get(self, request, *args, **kwargs):

        students = Student.objects.all()

        serializer = self.serializer_class(students, many=True)

        return Response(serializer.data, status=200)
    def post(self, request, *args, **kwargs):

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():

            serializer.save()

            data = {'msg': 'student created successfully'}

            return Response(data, status=201)

        return Response(serializer.errors, status=400)

class StudentRetrieveUpdateDestroyView(APIView):

    serializer_class = StudentSerializer

    # authentication_classes = [BasicAuthentication]
    authentication_classes = [TokenAuthentication]

    def get_permissions(self):
        permissions = [IsAuthenticated]
        return [permission() for permission in permissions]

    def get(self, request, *args, **kwargs):

        id = kwargs.get('id')

        student = Student.objects.get(id=id)

        serializer = self.serializer_class(student)

        return Response(serializer.data, status=200)
    
    def patch(self, request, *args, **kwargs):

        id = kwargs.get('id')

        student = Student.objects.get(id=id)

        serializer = self.serializer_class(data=request.data,instance=student,partial=True)

        if serializer.is_valid():

            serializer.save()

            data = {'msg': 'student updated successfully'}

            return Response(data, status=200)

        return Response(serializer.errors, status=400)

    def delete(self, request, *args, **kwargs):

        id = kwargs.get('id')

        student = Student.objects.get(id=id)

        student.delete()

        data = {'msg': 'student deleted successfully'}

        return Response(data, status=204)
class RegisterView(APIView):

    serializer_class = ProfileSerializer

    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():

            username = serializer.validated_data.get('username')

            password = serializer.validated_data.get('password')

            Profile = serializer.save()

            Profile.set_password(password)

            Profile.save()

            token, created = Token.objects.get_or_create(user=Profile)

            data = {
                'msg': 'user created successfully',
                'token': token.key
            }

            return Response(data, status=201)

        return Response(serializer.errors, status=400)