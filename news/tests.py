from django.test import TestCase
from django.urls import reverse

from .models import Article, Category, ContactMessage


class NewsPageTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(name="World")
        cls.article = Article.objects.create(
            title="Transit changes announced",
            category=cls.category,
            summary="A short report about new transit plans.",
            body="The full report.",
            image="articles/2026/11/test-cover.jpg",
            source_url="https://example.com/transit",
            source_name="Example News",
            image_credit="Example Photographer, CC BY 4.0",
            image_credit_url="https://example.com/photo",
            image_license_url="https://creativecommons.org/licenses/by/4.0/",
            is_published=True,
        )
        Article.objects.create(
            title="Unpublished transit update",
            category=cls.category,
            summary="Not public.",
            body="Draft content.",
            is_published=False,
        )

    def test_article_detail_displays_published_story(self):
        response = self.client.get(
            reverse("article_detail", args=[self.article.slug])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.article.title)
        self.assertContains(response, self.article.body)
        self.assertContains(response, 'alt="Transit changes announced"')
        self.assertContains(response, self.article.source_url)
        self.assertContains(response, self.article.source_name)
        self.assertContains(response, 'href="https://example.com/photo"')
        self.assertContains(response, 'href="https://creativecommons.org/licenses/by/4.0/"')

    def test_article_detail_does_not_expose_unpublished_story(self):
        response = self.client.get("/article/unpublished-transit-update/")

        self.assertEqual(response.status_code, 404)

    def test_latest_news_search_only_returns_matching_published_stories(self):
        response = self.client.get(
            reverse("latest_news"),
            {"q": "transit"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.article.title)
        self.assertNotContains(response, "Unpublished transit update")

    def test_homepage_prioritizes_published_nepal_stories(self):
        nepal_category = Category.objects.get(slug="nepal")
        nepal_article = Article.objects.create(
            title="New local report",
            category=nepal_category,
            summary="A report from Nepal.",
            body="Reported details.",
            image="articles/2026/11/test-cover.jpg",
            is_published=True,
        )

        response = self.client.get(reverse("index"))

        self.assertEqual(response.context["lead_article"], nepal_article)
        self.assertContains(response, "/media/articles/2026/11/test-cover.jpg")
        self.assertContains(response, 'alt="New local report"')


class ContactPageTests(TestCase):
    def test_contact_page_has_a_form_and_navigation_link(self):
        response = self.client.get(reverse("contact"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="name"')
        self.assertContains(response, 'name="email"')
        self.assertContains(response, 'name="subject"')
        self.assertContains(response, 'name="message"')
        self.assertContains(response, "Contact</a>")
        self.assertContains(response, "csrfmiddlewaretoken")

    def test_valid_contact_submission_is_saved_and_confirmation_shown(self):
        response = self.client.post(
            reverse("contact"),
            {
                "name": "A Reader",
                "email": "reader@example.com",
                "subject": "Story feedback",
                "message": "I have a correction to suggest.",
                "privacy_acknowledged": "on",
            },
        )

        self.assertRedirects(
            response,
            reverse("contact"),
            fetch_redirect_response=False,
        )
        contact_message = ContactMessage.objects.get()
        self.assertEqual(contact_message.name, "A Reader")
        self.assertEqual(contact_message.email, "reader@example.com")
        self.assertTrue(contact_message.privacy_acknowledged)
        response = self.client.get(reverse("contact"))
        self.assertContains(response, "Your message has been received.")

    def test_contact_submission_requires_privacy_acknowledgement(self):
        response = self.client.post(
            reverse("contact"),
            {
                "name": "A Reader",
                "email": "reader@example.com",
                "subject": "Story feedback",
                "message": "I have a correction to suggest.",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)
        self.assertContains(response, "This field is required.")

    def test_contact_submission_rejects_invalid_email(self):
        response = self.client.post(
            reverse("contact"),
            {
                "name": "A Reader",
                "email": "not-an-email",
                "subject": "Story feedback",
                "message": "I have a correction to suggest.",
                "privacy_acknowledged": "on",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)
        self.assertContains(response, "Enter a valid email address.")
