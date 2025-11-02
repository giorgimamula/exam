from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def films(request):
    movies = [
        {'name': 'Joker', 'imdb': 7.5},
        {'name': 'Inception', 'imdb': 8.8},
        {'name': 'Avengers: Endgame', 'imdb': 8.4},
        {'name': 'Fast & Furious', 'imdb': 6.9},
    ]
    context = {'movies': movies}
    return render(request, 'films.html', context)
