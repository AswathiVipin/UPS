from django.shortcuts import render, redirect, get_object_or_404

from django.contrib.auth import login, logout, get_user_model

from django.contrib.auth.forms import AuthenticationForm

from django.contrib.auth.decorators import login_required

from .forms import RegisterForm

User = get_user_model()

#Home
def home(request):
    return render(request,'home.html')



# REGISTER

def register_view(request):

    if request.method == "POST":
        form = RegisterForm(request.POST, request.FILES)

        if form.is_valid():

            user = form.save(commit=False)

            user.set_password(form.cleaned_data['password'])

            user.save()

            return redirect('login')
    
    else:
        form=RegisterForm()

    return render(request, 'register.html', {'form': form})

# LOGIN

def login_view(request):

    form = AuthenticationForm(request, data=request.POST or None)

 
    if form.is_valid():

        user = form.get_user()

        login(request, user)

        return redirect('dashboard')

 
    return render(request, 'login.html', {'form': form})




# DASHBOARD

@login_required

def dashboard(request):

    return render(request, 'dashboard.html')

# LOGOUT

def logout_view(request):

    logout(request)

    return redirect('login')


#Edit

def edit(request,id):

    user = get_object_or_404(User, id=id)

    if request.method == "POST":

        form = RegisterForm(request.POST, request.FILES, instance=user)

        if form.is_valid():

            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()

            return redirect('home')

    else:

        form = RegisterForm(instance=user)

    return render(request, "edit.html", {"form": form})

