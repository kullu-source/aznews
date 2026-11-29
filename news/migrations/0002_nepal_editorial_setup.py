from django.db import migrations, models


def add_nepal_categories(apps, schema_editor):
    Category = apps.get_model("news", "Category")
    categories = (
        ("Nepal", "nepal", "National news and reporting from across Nepal."),
        ("Politics", "politics", "Politics, policy, and public affairs."),
        ("Province & Local", "province-local", "Provincial and local reporting."),
        ("Economy", "economy", "Business, markets, and economic coverage."),
        ("Society", "society", "People, education, health, and social issues."),
    )
    for name, slug, description in categories:
        category, created = Category.objects.get_or_create(
            name=name,
            defaults={"slug": slug, "description": description},
        )
        if not created and not category.slug:
            category.slug = slug
            category.save(update_fields=["slug"])


class Migration(migrations.Migration):
    dependencies = [
        ("news", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="article",
            name="image_alt",
            field=models.CharField(
                blank=True,
                help_text="Describe the cover image for screen readers.",
                max_length=220,
            ),
        ),
        migrations.AddField(
            model_name="article",
            name="image_credit",
            field=models.CharField(
                blank=True,
                help_text="Photographer or licensed image source.",
                max_length=180,
            ),
        ),
        migrations.AddField(
            model_name="article",
            name="source_url",
            field=models.URLField(
                blank=True,
                help_text="Link to the original reporting or a primary source.",
            ),
        ),
        migrations.RunPython(
            add_nepal_categories,
            migrations.RunPython.noop,
        ),
    ]
