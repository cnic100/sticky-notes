from django.urls import path
from . import views

urlpatterns = [
    path("", views.Board.as_view(), name="board"),
    path("new/", views.Add.as_view(), name="add"),
    path("<int:pk>/", views.Edit.as_view(), name="edit"),
    path("<int:pk>/delete/", views.Remove.as_view(), name="remove"),
]
