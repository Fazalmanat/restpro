from django.db import models
import uuid
# Create your models here.
class Player(models.Model):
    name=models.CharField(max_length=50)
    level=models.IntegerField()
    party=models.CharField(max_length=50)
    def __str__(self):
        return self.name
    
class Npc(models.Model):
    name=models.CharField(max_length=50)
    region=models.CharField(max_length=50)
    quest=models.CharField(max_length=50)
    def __str__(self):
        return self.name
    
class Boss(models.Model):
    uuid=models.UUIDField(default=uuid.uuid4,unique=True,editable=False)
    name=models.CharField(max_length=50)
    rewards=models.CharField(max_length=50)
    def __str__(self):
        return self.name