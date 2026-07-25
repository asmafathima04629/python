class Movie:
    def __init__(self, director, movie_name, rating):
        self.director = director
        self.movie_name = movie_name
        self.rating = rating

    def display(self):
        print("Director:", self.director)
        print("Movie Name:", self.movie_name)
        print("Rating:", self.rating)

m1 = Movie("S. Shankar", "Enthiran", 4.8)
m2 = Movie("Lokesh Kanagaraj", "Leo", 4.5)

m1.display()
print()
m2.display()

