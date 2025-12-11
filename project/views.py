# project/views.py

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def test(request):
    """
    Simple test endpoint:
    - Token बरोबर असेल तर status: Success + username परत देईल
    """
    return Response({
        "status": "Success",
        "username": request.user.username,
    })
