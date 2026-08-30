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

def movie_detail(request, movie_id):
    movie = next((m for m in MOVIES if m["id"] == movie_id), None)
    if movie is None:
        return render(request, "cinema/movie_not_found.html")
    return render(request, "cinema/movie_detail.html", {"movie": movie})

def book_ticket(request, movie_id):
    movie = next((m for m in MOVIES if m["id"] == movie_id), None)
    if movie is None:
        return render(request, "cinema/movie_not_found.html")

    error = None
    success = None

    if request.method == "POST":
        customer_name = request.POST.get("customer_name", "").strip()
        tickets = request.POST.get("tickets", "")

        if not customer_name:
            error = "Name cannot be empty."
        elif movie["seats_available"] == 0:
            error = "This movie is sold out."
        elif not tickets.isdigit() or int(tickets) <= 0:
            error = "Number of tickets must be greater than zero."
        elif int(tickets) > movie["seats_available"]:
            error = "Not enough seats available."
        else:
            tickets = int(tickets)
            movie["seats_available"] -= tickets
            success = {
                "movie_title": movie["title"],
                "customer_name": customer_name,
                "tickets": tickets,
            }

    context = {"movie": movie, "error": error, "success": success}
    return render(request, "cinema/book_ticket.html", context)

def bookings_page(request):
    movies = [m for m in MOVIES if m["seats_available"] > 0]
    return render(request, "cinema/bookings.html", {"movies": movies})

def home(request):
    return render(request, "cinema/home.html")

