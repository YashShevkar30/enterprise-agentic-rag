from django.db import models
from pgvector.django import VectorField

class Document(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    )
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return self.title

class DocumentChunk(models.Model):
    document = models.ForeignKey(Document, related_name='chunks', on_delete=models.CASCADE)
    content = models.TextField()
    page_number = models.IntegerField(null=True, blank=True)
    embedding = VectorField(dimensions=384, null=True, blank=True) # 384 for standard sentence-transformers like all-MiniLM-L6-v2

    def __str__(self):
        return f"Chunk of {self.document.title}"
