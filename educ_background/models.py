from django.db import models

class ModelForm(models.Model):
  school_name = models.CharField(max_length=100)
  school_address = models.CharField(max_length=100)
  honors = models.CharField(max_length=100)

  def  __str__(self):
    return f"{self.school_name}, {self.school_address}, {self.honors}"
