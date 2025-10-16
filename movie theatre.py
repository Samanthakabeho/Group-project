class Movie:
    def __init__(self,title,seats):
       self.title = title
       self.seats = seats
       
class Booking_system:
    def __init__(self):
        self.movies = {}

    def add_movie(self, movie):
        self.movies[movie.title] = movie

    def book_seat(self, title):
        if title in self.movies and self.movies[title].seats > 0:
            self.movies[title].seats -= 1
            print(f"Seat booked for {title}. Remaining seats: {self.movies[title].seats}")
        else:
            print(f"{title} not found or no seats available.")

    def cancel_booking(self, title):
        if title in self.movies:
            self.movies[title].seats += 1
            print(f"Booking cancelled for {title}. Remaining seats: {self.movies[title].seats}")
        else:
            print(f"{title} not found")

    def available_movies(self):
        available = [movie for movie, obj in self.movies.items() if obj.seats > 0]
        if available:
            print("Available movies:")
            for movie in available:
                print(f"{movie} - {self.movies[movie].seats} seats left")
        else:
            print("No movies available.")
    
       
       