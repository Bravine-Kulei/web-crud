from django.db import models


class Task(models.Model):
    
    title = models.CharField(max_length=255, help_text="Short title describing the task.")
    description = models.TextField(
        blank=True,
        help_text="Optional, longer free-form description of the task.",
    )
    is_completed = models.BooleanField(
        default=False,
        help_text="Marks whether this task has been completed.",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="When this task was first created.",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="When this task was last updated.",
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.title} ({'done' if self.is_completed else 'pending'})"

