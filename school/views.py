from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404,redirect
from .models import *
from django.contrib import messages
# Create your views here.
from django.http import JsonResponse
from .models import Notification

# Create your views here.

def index(request):
  return render(request, "authentication/login.html")

def homepage(request):
  return render(request, "Home/index.html")



def dashboard(request):
    unread_notification = Notification.objects.filter(user=request.user, is_read=False)
    unread_notification_count = unread_notification.count()
    return render(request, "students/student-dashboard.html")



def mark_notification_as_read(request):
    if request.method == 'POST':
        notification = Notification.objects.filter(user=request.user, is_read=False)
        notification.update(is_read=True)
        return JsonResponse({'status': 'success'})
    return HttpResponseForbidden()

def clear_all_notification(request):
    if request.method == "POST":
        notification = Notification.objects.filter(user=request.user)
        notification.delete()
        return JsonResponse({'status': 'success'})
    return HttpResponseForbidden