from django.urls import path
from .views import notes, note_detail


urlpatterns = [

    path(
        "notes/",
        notes
    ),

    path(
        "notes/<str:id>/",
        note_detail
    )

]