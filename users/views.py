from django.shortcuts import render
from .models import User

# Create your views here.
def users_list(request):
    get_users = User.objects.all()
    
    data = {
        'get_users': get_users
    }
    
    return render(request, 'users_list.html', data)