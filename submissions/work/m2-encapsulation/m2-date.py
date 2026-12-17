class Date:
    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year

    @classmethod
    def from_string(cls, text):
        day, month, year = map(int, text.split("-"))
        return cls(day, month, year)

    @staticmethod
    def is_leap(year):
        return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

    def describe(self):
        return f"{self.day:02d}/{self.month:02d}/{self.year}"


d = Date.from_string("15-08-1947")
print(d.describe())
print(Date.is_leap(2000))
print(Date.is_leap(1900))