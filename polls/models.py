from django.db import models
import datetime
from django.contrib import admin
from django.db import models
from django.utils import timezone
class Question(models.Model):
    question_text=models.CharField(max_length=200)
    pub_date=models.DateTimeField('Date published')
    @admin.display(boolean=True, ordering='pub_date',description='Published recenty?')
    def was_published_recently(self) -> bool:
        return timezone.now() - datetime.timedelta(days=1   ) <=self.pub_date <= timezone.now()
   
    def __str__(self) -> str:
        return self.question_text

class Choice(models.Model):
    question=models.ForeignKey(Question,on_delete=models.CASCADE)
    choice_text=models.CharField(max_length=200)
    vote=models.IntegerField(default=0)
    
    def __str__(self) -> str:
        return self.choice_text