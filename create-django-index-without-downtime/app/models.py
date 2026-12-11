from django.db import models


class Sale(models.Model):
    sold_at = models.DateTimeField(
        auto_now_add=True,
    )
    charged_amount = models.PositiveIntegerField()

    class Meta:
        indexes = [
            models.Index(fields=["sold_at"], name="app_sale_sold_at_idx"),
        ]
