from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("news", "0002_nepal_editorial_setup"),
    ]

    operations = [
        migrations.AddField(
            model_name="article",
            name="source_name",
            field=models.CharField(
                blank=True,
                help_text="Name of the publication or organisation linked above.",
                max_length=120,
            ),
        ),
    ]
