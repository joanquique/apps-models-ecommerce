from django.db import models

class Cart(models.Model):
    user = models.ForeignKey("auth.User", on_delete=models.CASCADE)
    products = models.ManyToManyField("product.Product", blank=True)

    def __str__(self):
        return f"Cart #{self.id} - {self.user.username}"