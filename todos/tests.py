from django.test import TestCase
from django.urls import reverse
from todos.models import Todo
from todos.forms import TodoForm
from datetime import date

# -----------------------------
# Model tests
# -----------------------------
class TodoModelTest(TestCase):
    def test_create_todo(self):
        todo = Todo.objects.create(
            title="Test task",
            description="A sample description",
            due_date=date.today(),
            resolved=False,
        )
        self.assertEqual(todo.title, "Test task")
        self.assertFalse(todo.resolved)

# -----------------------------
# Form tests
# -----------------------------
class TodoFormTest(TestCase):
    def test_valid_form(self):
        form = TodoForm(
            data={
                "title": "Write tests",
                "description": "Testing forms",
                "due_date": date.today(),
                "resolved": False,
            }
        )
        self.assertTrue(form.is_valid())

    def test_invalid_form(self):
        form = TodoForm(data={"title": ""})  # missing required field
        self.assertFalse(form.is_valid())

# -----------------------------
# View tests
# -----------------------------
class TodoViewTests(TestCase):
    def setUp(self):
        self.todo = Todo.objects.create(
            title="Test View Todo",
            description="Test desc",
            due_date=date.today(),
            resolved=False,
        )

    def test_list_view(self):
        response = self.client.get(reverse("todo_list"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "todos/todo_list.html")
        self.assertContains(response, "Test View Todo")

    def test_create_view(self):
        response = self.client.post(
            reverse("todo_create"),
            {
                "title": "New Todo",
                "description": "",
                "due_date": date.today(),
                "resolved": False,
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Todo.objects.count(), 2)

    def test_update_view(self):
        response = self.client.post(
            reverse("todo_update", args=[self.todo.id]),
            {
                "title": "Updated Todo",
                "description": "Updated",
                "due_date": date.today(),
                "resolved": True,
            },
        )
        self.assertEqual(response.status_code, 302)
        self.todo.refresh_from_db()
        self.assertEqual(self.todo.title, "Updated Todo")
        self.assertTrue(self.todo.resolved)

    def test_delete_view(self):
        response = self.client.post(reverse("todo_delete", args=[self.todo.id]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Todo.objects.count(), 0)
