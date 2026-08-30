from django.shortcuts import render

from cinema.data import MOVIES


def movie_list(request):
    context = {"movies": MOVIES}
    return render(request, "cinema/movie_list.html", context)

def home(request):
    return render(request, "cinema/home.html")
