from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status
import django_rq
from .serializers import DocumentSerializer
from .tasks import process_document

class DocumentUploadView(APIView):
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request, *args, **kwargs):
        serializer = DocumentSerializer(data=request.data)
        if serializer.is_valid():
            document = serializer.save()
            # Queue the processing task using django_rq
            django_rq.enqueue(process_document, document.id)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class QueryAgentView(APIView):
    def post(self, request, *args, **kwargs):
        # Placeholder for LangGraph agent query handling
        query = request.data.get('query')
        if not query:
            return Response({'error': 'No query provided'}, status=status.HTTP_400_BAD_REQUEST)
        
        # We will implement LangGraph streaming logic later
        return Response({'answer': f'You asked: {query}. The agent logic is pending.'})
