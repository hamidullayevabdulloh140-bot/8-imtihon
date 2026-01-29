import random
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken
from django.core.mail import send_mail
from django.conf import settings

from .serializers import RegisterSerializer, VerifySerializer, LoginSerializer

User = get_user_model()

class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            
            code = str(random.randint(100000, 999999))
            user.verification_code = code
            user.save()
            
            send_mail(
                subject='Event App - Verification Code',
                message=f'''
                Hello {user.username}!
                
                Your verification code is: {code}
                
                Enter this code to verify your account.
                
                Best regards,
                Event App Team
                ''',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
                fail_silently=False,
            )
            
            return Response({
                "message": "User registered successfully. Check console for verification code.",
                "user_id": user.id,
                "email": user.email,
                "code": code 
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class VerifyView(APIView):
    def post(self, request):
        serializer = VerifySerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            code = serializer.validated_data['code']
            
            try:
                user = User.objects.get(email=email)
            except User.DoesNotExist:
                return Response({"error": "User not found"}, status=404)
            
            if user.verification_code != code:
                return Response({"error": "Invalid verification code"}, status=400)
            
            user.is_verified = True
            user.verification_code = None
            user.save()
            
            refresh = RefreshToken.for_user(user)
            
            return Response({
                "message": "User verified successfully!",
                "email": user.email,
                "username": user.username,
                "access_token": str(refresh.access_token),
                "refresh_token": str(refresh),
            })
        
        return Response(serializer.errors, status=400)

class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            password = serializer.validated_data['password']
            
            try:
                user = User.objects.get(email=email)
            except User.DoesNotExist:
                return Response({"error": "Invalid credentials"}, status=400)
            
            if not user.check_password(password):
                return Response({"error": "Invalid credentials"}, status=400)
            
            if not user.is_verified:
                return Response({"error": "Please verify your email first"}, status=403)
            
            refresh = RefreshToken.for_user(user)
            
            return Response({
                "message": "Login successful",
                "user_id": user.id,
                "email": user.email,
                "username": user.username,
                "access_token": str(refresh.access_token),
                "refresh_token": str(refresh),
            })
        
        return Response(serializer.errors, status=400)