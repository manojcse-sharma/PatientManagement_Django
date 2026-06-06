from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import UserInfo
from django.contrib import messages
from django.http import JsonResponse

def index(request):
    """Main page with Register and Check buttons"""
    return render(request, 'commoninfo/index.html')

def addUserInfo(request):
    """Handle user registration"""
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        uniqueID = request.POST.get('uniqueID', '').strip()
        dateOfBirth = request.POST.get('dateOfBirth', '').strip()
        email = request.POST.get('email', '').strip()
        
        # Validation
        if not all([first_name, last_name, uniqueID, dateOfBirth, email]):
            messages.error(request, 'All fields are required!')
            return redirect('add_user')
        
        # Check if uniqueID already exists
        if UserInfo.objects.filter(uniqueID=uniqueID).exists():
            messages.error(request, f'Patient with UID {uniqueID} is already registered!')
            return redirect('add_user')
        
        try:
            # Create or get user
            user, created = User.objects.get_or_create(
                username=uniqueID,
                defaults={
                    'first_name': first_name,
                    'last_name': last_name,
                    'email': email,
                }
            )
            
            # Create UserInfo
            userinfo = UserInfo.objects.create(
                user=user,
                uniqueID=uniqueID,
                dateOfBirth=dateOfBirth
            )
            
            messages.success(request, 'Successfully added!!')
            return redirect('add_user')
        
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
            return redirect('add_user')
    
    return render(request, 'commoninfo/add.html')

def fetchUserInfo(request):
    """Fetch user info based on uniqueID"""
    user_data = None
    error_message = None
    
    if request.method == 'POST':
        uniqueID = request.POST.get('uniqueID', '').strip()
        
        if not uniqueID:
            error_message = 'Please enter a UID!'
        else:
            try:
                userinfo = UserInfo.objects.get(uniqueID=uniqueID)
                user_data = {
                    'name': f"{userinfo.user.first_name} {userinfo.user.last_name}",
                    'uniqueID': userinfo.uniqueID,
                    'dateOfBirth': userinfo.dateOfBirth.strftime('%Y-%m-%d'),
                    'email': userinfo.user.email,
                }
            except UserInfo.DoesNotExist:
                error_message = f'Patient with UID {uniqueID} is not registered. Please register first!'
    
    context = {
        'user_data': user_data,
        'error_message': error_message,
    }
    
    return render(request, 'commoninfo/fetch.html', context)
