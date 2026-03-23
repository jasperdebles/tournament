class Tournament:
    tournaments = []

    def __init__(self, name, tour, rounds, prize_money, start_date, end_date):
        self.name = name
        self.tour = tour          # e.g., "ATP" or "WTA"
        self.rounds = rounds
        self.prize_money = prize_money
        self.start_date = start_date
        self.end_date = end_date

        Tournament.tournaments.append(self)

    def __str__(self):
        return f"{self.tour} of {self.name}"

    # Class method to get all tournaments
    @classmethod
    def all_tournaments(cls):
        return cls.tournaments

    # Class method to get "my tournaments" by gender
    @classmethod
    def my_tournaments(cls, gender):
        if gender == "male":
            return [t for t in cls.tournaments if t.tour == "ATP"]
        elif gender == "female":
            return [t for t in cls.tournaments if t.tour == "WTA"]
        else:
            raise ValueError("invalid gender specified in input")
