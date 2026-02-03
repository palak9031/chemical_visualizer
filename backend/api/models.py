from django.db import models

class EquipmentUpload(models.Model):
    filename = models.CharField(max_length=255)
    upload_date = models.DateTimeField(auto_now_add=True)
    summary_data = models.JSONField() 

    def __str__(self):
        return self.filename