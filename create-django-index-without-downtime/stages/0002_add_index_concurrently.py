from django.contrib.postgres.operations import AddIndexConcurrently
from django.db import migrations, models


class Migration(migrations.Migration):
    atomic = False

    dependencies = [
        ("app", "0001_initial"),
    ]

    operations = [
        AddIndexConcurrently(
            model_name="sale",
            index=models.Index(
                fields=["sold_at"], name="app_sale_sold_at_idx"
            ),
        ),
    ]
