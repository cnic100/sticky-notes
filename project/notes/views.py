from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .models import Note


class Board(ListView):
    model = Note
    template_name = "board.html"

    def get_queryset(self):
        term = self.request.GET.get("q", "").strip()
        return Note.objects.filter(Q(title__icontains=term) | Q(content__icontains=term))


class Editor:
    model = Note
    fields = ["title", "content", "done"]
    template_name = "editor.html"
    success_url = reverse_lazy("board")


class Add(Editor, CreateView):
    pass


class Edit(Editor, UpdateView):
    pass


class Remove(DeleteView):
    model = Note
    template_name = "confirm.html"
    success_url = reverse_lazy("board")
    http_method_names = ["get", "post", "head", "options"]
