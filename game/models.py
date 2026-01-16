from django.db import models
from django.utils import timezone


class QuizSettings(models.Model):
    max_time_seconds = models.PositiveIntegerField(default=300)

    def __str__(self) -> str:
        return f"Quiz settings ({self.max_time_seconds}s)"


class Candidate(models.Model):
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    email = models.EmailField()
    started_at = models.DateTimeField(default=timezone.now)
    finished_at = models.DateTimeField(null=True, blank=True)
    score = models.PositiveIntegerField(default=0)

    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}"


class Snippet(models.Model):
    title = models.CharField(max_length=120)
    code = models.TextField()
    option_a = models.CharField(max_length=40)
    option_b = models.CharField(max_length=40)
    option_c = models.CharField(max_length=40)
    correct_language = models.CharField(max_length=40)

    def __str__(self) -> str:
        return self.title


class Answer(models.Model):
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, related_name="answers")
    snippet = models.ForeignKey(Snippet, on_delete=models.CASCADE)
    selected_language = models.CharField(max_length=40)
    is_correct = models.BooleanField(default=False)

    class Meta:
        unique_together = ("candidate", "snippet")

    def __str__(self) -> str:
        return f"{self.candidate} -> {self.snippet}"
