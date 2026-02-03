from django.db import models


class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return f"{self.id} - {self.name}"
    
class ImportanceLevel(models.TextChoices):
    LOW ='Low'
    MEDIUM ='Medium'
    HIGH ='High'

class Todo(models.Model):
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=500)
    completed = models.BooleanField(default=False)
    deadline = models.DateTimeField(null=True, blank=True)
    importance = models.CharField(max_length=100, choices=ImportanceLevel.choices, null=True, blank=True)

    owner = models.ForeignKey(Person, on_delete=models.CASCADE, null=True, related_name='todos', blank=True)

    def __str__(self):
        return f"{self.id}: {self.title} - {'Completed' if self.completed else 'Pending'}"