from django.urls import path
from .views import DocumentUploadView, QueryAgentView

urlpatterns = [
    path('upload/', DocumentUploadView.as_view(), name='document-upload'),
    path('query/', QueryAgentView.as_view(), name='query-agent'),
]
