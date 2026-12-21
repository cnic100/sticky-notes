from django.db import models


class Note(models.Model):
    title = models.CharField(max_length=120)
    content = models.TextField()
    done = models.BooleanField(default=False)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["done", "-updated", "-pk"]

    def __str__(self):
        return self.title
