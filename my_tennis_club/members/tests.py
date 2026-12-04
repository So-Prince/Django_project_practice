from django.test import TestCase
from django.urls import reverse

from .models import Member


class MembersViewTests(TestCase):
    def setUp(self):
        self.url = reverse("members")

    def test_members_page_returns_success(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "all_members.html")

    def test_members_are_rendered(self):
        Member.objects.create(firstname="Ada", lastname="Lovelace")
        response = self.client.get(self.url)

        self.assertContains(response, "Ada Lovelace")

    def test_members_are_ordered_alphabetically(self):
        Member.objects.create(firstname="Grace", lastname="Hopper")
        Member.objects.create(firstname="Ada", lastname="Lovelace")

        response = self.client.get(self.url)
        rendered = response.content.decode()

        self.assertLess(rendered.index("Grace Hopper"), rendered.index("Ada Lovelace"))

    def test_empty_member_list_renders(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No members have been added yet.")
