import logging
from rest_framework.views import APIView
from rest_framework.response import Response

logger = logging.getLogger('django.request')

class LogTestAPI(APIView):
    def get(self, request):
        logger.info(f"GET request made to LogTestAPI by {request.user}")
        return Response({"message": "Logging Successful!"})
