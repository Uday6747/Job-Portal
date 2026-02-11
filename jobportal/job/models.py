from django.db import models

class Job(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    application_link = models.URLField()
    last_date = models.DateField()
    date_posted = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
