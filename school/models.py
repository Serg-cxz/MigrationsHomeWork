from django.db import models


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.subject})"


class Student(models.Model):
    name = models.CharField(max_length=100)

    # НОВАЯ СВЯЗЬ: много учителей, с обратным именем 'students'
    teachers = models.ManyToManyField(Teacher, related_name='students')

    def __str__(self):
        return self.name