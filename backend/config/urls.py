from django.contrib import admin
from django.urls import path
from api.views import FileUploadView
from django.http import HttpResponse

# Simple "Welcome" function
def home(request):
    return HttpResponse("🚀 Backend is Running! Go use the Frontend.")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/upload/', FileUploadView.as_view()),
    path('', home),  
]