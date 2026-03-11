from django.shortcuts import render, get_object_or_404, redirect
from .models import Movie, Review
from .forms import ReviewForm, SignUpForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q

def home(request):
    q = request.GET.get('q','')
    movies = Movie.objects.all().order_by('title')
    if q:
        movies = movies.filter(Q(title__icontains=q) | Q(genre__icontains=q))
    paginator = Paginator(movies, 12)
    page = request.GET.get('page')
    movies = paginator.get_page(page)
    return render(request,'home.html',{'movies':movies,'q':q})

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    form = ReviewForm()
    return render(request,'movie_detail.html',{'movie':movie,'form':form})

@login_required
def add_review(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            rev = form.save(commit=False)
            rev.movie = movie
            rev.user = request.user
            rev.save()
            return redirect('movie_detail', pk=movie.pk)
    return redirect('movie_detail', pk=movie.pk)

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request,'signup.html',{'form':form})

@login_required
def profile(request):
    reviews = request.user.reviews.select_related('movie').all()
    return render(request,'profile.html',{'reviews':reviews})

def about(request):
    return render(request, "about.html")
