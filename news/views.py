from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactMessageForm
from .models import Article, Category


def index(request):
    articles = Article.objects.filter(is_published=True).select_related("category")
    nepal_articles = articles.exclude(category__slug="world")
    world_articles = articles.filter(category__slug="world")[:4]
    lead_article = (
        nepal_articles.filter(is_featured=True).first() or nepal_articles.first()
    )
    if lead_article:
        headlines = nepal_articles.exclude(pk=lead_article.pk)[:4]
        latest_articles = nepal_articles.exclude(pk=lead_article.pk)[4:10]
    else:
        headlines = []
        latest_articles = []
    categories = Category.objects.filter(articles__is_published=True).distinct()

    context = {
        "lead_article": lead_article,
        "headlines": headlines,
        "latest_articles": latest_articles,
        "world_articles": world_articles,
        "categories": categories,
    }
    return render(request, "news/index.html", context)


def about(request):
    return render(request, "news/about.html")


def category(request, slug=None):
    categories = Category.objects.filter(articles__is_published=True).distinct()
    selected_category = None
    articles = Article.objects.filter(is_published=True).select_related("category")

    if slug:
        selected_category = get_object_or_404(Category, slug=slug)
        articles = articles.filter(category=selected_category)

    context = {
        "categories": categories,
        "selected_category": selected_category,
        "articles": articles,
    }
    return render(request, "news/categori.html", context)


def contact(request):
    form_data = request.POST if request.method == "POST" else None
    form = ContactMessageForm(form_data)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(
            request,
            "Thanks for getting in touch. Your message has been received.",
        )
        return redirect("contact")
    return render(request, "news/contact.html", {"form": form})


def details(request, slug=None):
    if slug:
        article = get_object_or_404(
            Article.objects.select_related("category", "author"),
            slug=slug,
            is_published=True,
        )
    else:
        article = (
            Article.objects.filter(is_published=True)
            .select_related("category", "author")
            .first()
        )

    related_articles = (
        Article.objects.filter(is_published=True)
        .select_related("category")
        .exclude(pk=getattr(article, "pk", None))[:4]
    )

    context = {
        "article": article,
        "related_articles": related_articles,
    }
    return render(request, "news/details.html", context)


def latest_news(request):
    articles = Article.objects.filter(is_published=True).select_related("category")
    search_query = request.GET.get("q", "").strip()
    if search_query:
        articles = articles.filter(
            Q(title__icontains=search_query)
            | Q(summary__icontains=search_query)
            | Q(body__icontains=search_query)
            | Q(category__name__icontains=search_query)
        )
    return render(
        request,
        "news/latest_news.html",
        {"articles": articles, "search_query": search_query},
    )



