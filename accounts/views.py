from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response 
from .serializer import RegisterSerializer, LoginSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User



class RegisterView(APIView):

    def post(self,request):
        serializer = RegisterSerializer(data = self.request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'User Registered Successfully'}, status=201)
        return Response(serializer.errors, status=400)
 

    def get(self,request):

        user = User.objects.all()
        serializer = RegisterSerializer(user, many=True)
        return Response(serializer.data)


class LoginView(APIView):

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data['user']

        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        })