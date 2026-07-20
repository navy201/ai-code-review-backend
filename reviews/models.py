from django.db import models
from django.contrib.auth.models import User

class CodeSubmission(models.Model):
    LANGUAGE_CHOICES = [
        ('python', 'Python'),
        ('javascript', 'JavaScript'),
        ('java', 'Java'),
        ('cpp', 'C++'),
    ]

    user = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    null=True,
    blank=True
)
    title = models.CharField(max_length=200)
    language = models.CharField(max_length=20, choices=LANGUAGE_CHOICES)
    source_code = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class AIReview(models.Model):
    submission = models.OneToOneField(CodeSubmission, on_delete=models.CASCADE)

    bugs = models.TextField()

    security = models.TextField()

    performance = models.TextField()

    readability = models.TextField()

    best_practices = models.TextField()

    improved_code = models.TextField()

    overall_score = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review - {self.submission.title}"