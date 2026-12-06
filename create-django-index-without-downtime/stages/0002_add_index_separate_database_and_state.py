from django.db import migrations, models


class Migration(migrations.Migration):
    atomic = False

    dependencies = [
        ("app", "0001_initial"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.AddIndex(
                    model_name="sale",
                    index=models.Index(
                        fields=["sold_at"], name="app_sale_sold_at_idx"
                    ),
                ),
            ],
            database_operations=[
                migrations.RunSQL(
                    sql="""
                        CREATE INDEX CONCURRENTLY "app_sale_sold_at_idx"
                        ON "app_sale" ("sold_at");
                    """,
                    reverse_sql="""
                        DROP INDEX "app_sale_sold_at_idx";
                    """,
                ),
            ],
        ),
    ]
