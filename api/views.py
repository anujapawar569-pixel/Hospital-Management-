# api/views.py
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(["POST"])
def api_login(request):
    """
    Accepts JSON: { "username": "...", "password": "..." }
    Returns: { "status": "...", "token": "...", "username": "..." }
    """
    username = request.data.get("username")
    password = request.data.get("password")

    if not username or not password:
        return Response({"status": "missing credentials"}, status=400)

    user = authenticate(username=username, password=password)
    if user is None:
        return Response({"status": "Login Failed"}, status=400)

    token, _ = Token.objects.get_or_create(user=user)
    return Response({"status": "Login Success", "username": user.username, "token": token.key})


@api_view(["GET"])
def api_test(request):
    # optional simple GET to check server up
    return Response({"status": "OK"})
