from django.conf import settings
from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True, blank=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="articles",
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="articles",
    )
    summary = models.TextField(
        max_length=500,
        help_text="Short lead/excerpt shown on cards and listings.",
    )
    body = models.TextField(help_text="Full article content.")
    image = models.ImageField(
        upload_to="articles/%Y/%m/",
        blank=True,
        null=True,
        help_text="Optional uploaded cover image related to this article.",
    )
    image_alt = models.CharField(
        max_length=220,
        blank=True,
        help_text="Describe the cover image for screen readers; the title is used if blank.",
    )
    image_credit = models.CharField(
        max_length=180,
        blank=True,
        help_text="Photographer or licensed image source.",
    )
    image_credit_url = models.URLField(
        blank=True,
        help_text="Link to the image source or photographer.",
    )
    image_license_url = models.URLField(
        blank=True,
        help_text="Link to the image license, if required.",
    )
    source_url = models.URLField(
        blank=True,
        help_text="Link to the original reporting or a primary source.",
    )
    source_name = models.CharField(
        max_length=120,
        blank=True,
        help_text="Name of the publication or organisation linked above.",
    )
    is_breaking = models.BooleanField(default=False)
    is_featured = models.BooleanField(
        default=False,
        help_text="Promote this article as the main Nepal homepage story.",
    )
    is_published = models.BooleanField(
        default=False,
        help_text="Check this box to make the article visible on the site.",
    )
    views_count = models.PositiveIntegerField(default=0)
    published_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-published_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while Article.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Comment(models.Model):
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    name = models.CharField(max_length=120)
    email = models.EmailField()
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Comment by {self.name} on {self.article}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=160)
    message = models.TextField()
    privacy_acknowledged = models.BooleanField(
        default=False,
        help_text="The sender acknowledged that their details will be stored to respond.",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "contact message"
        verbose_name_plural = "contact messages"

    def __str__(self):
        return f"{self.subject} - {self.name}"