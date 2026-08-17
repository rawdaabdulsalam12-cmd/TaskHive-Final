from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Every URL of our app is defined inside tasks/urls.py and
    # included here under the root ('') of the site.
    path('', include('tasks.urls')),
]
