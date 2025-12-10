# by Kami Bigdely
# Extract class


class Actor:
    """Represents an actor with their personal and professional information."""
    def __init__(self, first_name, last_name, birth_year, movies, email):
        self.first_name = first_name
        self.last_name = last_name
        self.birth_year = birth_year
        self.movies = movies
        self.email = email

    def is_young_actor(self, threshold_year=1985):
        """Check if actor was born after the threshold year."""
        return self.birth_year > threshold_year

    def display_info(self):
        """Display actor's information."""
        print(self.first_name, self.last_name)
        print('Movies Played: ', end='')
        for movie in self.movies:
            print(movie, end=', ')
        print()

    def send_hiring_email(self):
        """Send hiring email to the actor."""
        print("email sent to: ", self.email)


def send_hiring_email(email):
    """Send hiring email to the given email address."""
    print("email sent to: ", email)


# Create actor objects
actors = [
    Actor('elizabeth', 'debicki', 1990,
          ['Tenet', 'Vita & Virgina', 'Guardians of the Galexy', 'The Great Gatsby'],
          'deb@makeschool.com'),
    Actor('Jim', 'Carrey', 1962,
          ['Ace Ventura', 'The Mask', 'Dubm and Dumber', 'The Truman Show', 'Yes Man'],
          'jim@makeschool.com')
]

for actor in actors:
    if actor.is_young_actor():
        actor.display_info()
        actor.send_hiring_email()