from django.db import migrations


class Migration(migrations.Migration):
    atomic = False

    dependencies = [
        ("app", "0001_initial"),
    ]

    operations = [
        migrations.RunSQL(
            'CREATE INDEX "app_sale_sold_at_idx" ON "app_sale" ("sold_at");',
            reverse_sql='DROP INDEX "app_sale_sold_at_idx";',
        ),
    ]
