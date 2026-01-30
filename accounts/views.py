from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import EmployeeProfile

@login_required
def home(request):
    profile = EmployeeProfile.objects.get(user=request.user)
    return render(request, 'home.html', {
        'role': profile.role.name
    })
