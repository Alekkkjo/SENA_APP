from django.contrib import admin
from django.urls import include, path

from aprendices.views import main as home_view

urlpatterns = [
    path("", home_view, name="home"),
    path("admin/", admin.site.urls),
    path("", include("aprendices.urls")),
    path("", include("instructores.urls")),
    path("", include("programas.urls")),
    path("", include("cursos.urls")),
]
