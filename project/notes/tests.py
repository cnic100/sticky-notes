from django.test import Client, TestCase
from .models import Note


class BoardTests(TestCase):
    def setUp(self):
        self.note = Note.objects.create(title="Garden", content="Water basil")
        self.url = f"/{self.note.pk}/"

    def test_create(self):
        """Saving a valid note redirects to the board and defaults to open."""
        response = self.client.post("/new/", {"title": "Read", "content": "Chapter one"})
        self.assertRedirects(response, "/")
        self.assertFalse(Note.objects.get(title="Read", content="Chapter one").done)

    def test_validation(self):
        """Blank fields and oversized titles show errors without inserting rows."""
        for title, body in [(" ", "a"), ("x" * 121, "a"), ("a", " ")]:
            response = self.client.post("/new/", {"title": title, "content": body})
            self.assertTrue(response.context["form"].errors)
        self.assertEqual(Note.objects.count(), 1)

    def test_read(self):
        """The board displays both title and content."""
        page = self.client.get("/")
        self.assertContains(page, "Garden")
        self.assertContains(page, "Water basil")

    def test_edit(self):
        """Editing updates the original row and supports completing and reopening."""
        for state in [True, False]:
            data = {"title": "Plants", "content": "Repot"}
            if state:
                data["done"] = "on"
            self.assertRedirects(self.client.post(self.url, data), "/")
            self.note.refresh_from_db()
            self.assertEqual((self.note.title, self.note.content, self.note.done),
                             ("Plants", "Repot", state))

    def test_search(self):
        """Case-insensitive title and body searches exclude unrelated notes."""
        Note.objects.create(title="School", content="Read")
        for word in [" GARDEN ", "BASIL"]:
            page = self.client.get("/", {"q": word})
            self.assertContains(page, "Water basil")
            self.assertNotContains(page, "School")
        self.assertContains(self.client.get("/?q=xyz"), "No matching notes")

    def test_order(self):
        """Open tasks appear ahead of completed tasks."""
        other = Note.objects.create(title="Past", content="Done", done=True)
        self.assertEqual(list(Note.objects.all()), [self.note, other])

    def test_delete(self):
        """Preview preserves the note and confirmed deletion restores the empty state."""
        url = self.url + "delete/"
        self.assertContains(self.client.get(url), "Cancel")
        self.assertTrue(Note.objects.exists())
        self.assertRedirects(self.client.post(url), "/")
        self.assertContains(self.client.get("/"), "Your board is empty")

    def test_missing(self):
        """Missing records return 404 for editing and removal."""
        self.assertEqual(self.client.get("/999/").status_code, 404)
        self.assertEqual(self.client.post("/999/delete/").status_code, 404)

    def test_text(self):
        """Markup in note content displays as plain text."""
        Note.objects.create(title="Example", content="<b>hello</b>")
        self.assertContains(self.client.get("/"), "&lt;b&gt;hello&lt;/b&gt;")

    def test_csrf(self):
        """A deletion without a CSRF token is rejected."""
        client = Client(enforce_csrf_checks=True)
        self.assertEqual(client.post(self.url + "delete/").status_code, 403)
        self.assertTrue(Note.objects.exists())
