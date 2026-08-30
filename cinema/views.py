from django.shortcuts import render

from cinema.data import MOVIES


def movie_list(request):
    movies = MOVIES

    genre = request.GET.get("genre")
    if genre:
        movies = [m for m in movies if m["genre"] == genre]

    available_only = request.GET.get("available")
    if available_only:
        movies = [m for m in movies if m["seats_available"] > 0]

    all_genres = sorted(set(m["genre"] for m in MOVIES))

    context = {
        "movies": movies,
        "genres": all_genres,
        "current_genre": genre,
        "current_available": available_only,
    }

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

