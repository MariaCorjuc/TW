
from django.shortcuts import render, redirect, get_object_or_404
from .models import Review, Post
from .forms import ReviewForm


def loadingscreen(request):
    return render(request, 'loading.html')


def login(request):
    return render(request, 'login.html')


def register(request):
    return render(request, 'register.html')


def home(request):
    posts = Post.objects.all().order_by('-post_date')
    reviews = Review.objects.all().order_by('-date')

    return render(request, 'home.html', {
        'posts': posts,
        'reviews': reviews
    })


def universities(request):
    return render(request, 'universities.html')


def tehnologii(request):
    return render(request, 'tehnologii.html')


def chatbot(request):
    return render(request, 'chatbot.html')


def galerie(request):
    return render(request, 'galerie.html')


def meals(request):
    return render(request, 'meals.html')


def submit_review(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ReviewForm()

    return render(request, 'submit_review.html', {'form': form})


def update_review(request, review_id):
    review = get_object_or_404(Review, id=review_id)

    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ReviewForm(instance=review)

    return render(request, 'update_review.html', {'form': form})


def delete_review(request, review_id):
    review = get_object_or_404(Review, id=review_id)

    if request.method == 'POST':
        review.delete_review()
        return redirect('home')

    return render(request, 'delete_review.html', {'review': review})

def post_detail(request, post_id):
    post = get_object_or_404(Post, pk=post_id)

    return render(request, 'post_detail.html', {
        'post': post
    })