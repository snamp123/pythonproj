from django.db import models

class Book(models.Model):
   # id = models.CharField(max_length=200)
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=200)
    authorName = models.CharField(max_length=100)
    cost = models.CharField(max_length=200)
    author_name = models.CharField(max_length=100)
    published_date = models.DateField()

    def __str__(self):
        return f"{self.title} by {self.author}"

