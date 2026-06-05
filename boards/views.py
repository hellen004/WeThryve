from django.shortcuts import render, redirect
from .forms import VisionBoardForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

def landing(request):
    return render(request, 'landing.html')

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('create')
    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('create')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})

@login_required
def create_board(request):
    if request.method == 'POST':
        form = VisionBoardForm(request.POST, request.FILES)
        if form.is_valid():
            board = form.save(commit=False)
            board.user = request.user
            board.save()
            return redirect('create')
    else:
        form = VisionBoardForm()

    return render(request, 'create.html', {'form': form})