from django.shortcuts import render

from cinema.data import MOVIES


def movie_list(request):
    context = {"movies": MOVIES}
    return render(request, "cinema/movie_list.html", context)

# def booking(request):
#     return render(request, "cinema/booking.html")
#
def movie_detail(request, movie_id):
    movie = next((m for m in MOVIES if m["id"] == movie_id), None)
    if movie is None:
        return render(request, "cinema/movie_not_found.html")
    return render(request, "cinema/movie_detail.html", {"movie": movie})

def home(request):
    return render(request, "cinema/home.html")

