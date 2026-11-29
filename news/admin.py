from django.contrib import admin
from .models import Article, Category, Comment, ContactMessage


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "author",
        "is_featured",
        "is_published",
        "published_at",
    )
    list_editable = ("is_featured", "is_published")
    list_filter = ("category", "is_featured", "is_published", "published_at")
    search_fields = ("title", "summary", "body", "source_name", "source_url")
    prepopulated_fields = {"slug": ("title",)}
    date_hierarchy = "published_at"
    readonly_fields = ("updated_at",)
    fieldsets = (
        (
            "Story",
            {
                "fields": (
                    "title",
                    "slug",
                    "category",
                    "summary",
                    "body",
                    "source_name",
                    "source_url",
                    "image",
                    "image_alt",
                    "image_credit",
                    "image_credit_url",
                    "image_license_url",
                )
            },
        ),
        (
            "Publishing",
            {
                "fields": (
                    "author",
                    "published_at",
                    "is_published",
                    "is_featured",
                    "is_breaking",
                )
            },
        ),
        (
            "Record details",
            {"fields": ("views_count", "updated_at"), "classes": ("collapse",)},
        ),
    )


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("name", "article", "is_approved", "created_at")
    list_filter = ("is_approved", "created_at")
    search_fields = ("name", "email", "body")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "name", "email", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("created_at",)
    list_editable = ("is_read",)