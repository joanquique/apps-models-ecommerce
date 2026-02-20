from django.db import models

class BillingProfile(models.Model):
    user = models.ForeignKey("auth.User", on_delete=models.CASCADE)
    address = models.ForeignKey("address.Address", on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} - BillingProfile"