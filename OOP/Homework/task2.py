import datetime

class Person:

    def __init__(self, name, country, birthdate):
        self.name = name
        self.country = country.lower()
        self.birthdate = birthdate

    def calculate_age(self):
        today = datetime.date.today()
        year = today.year
        birthdate = datetime.date.fromisoformat(self.birthdate)
        delta = - birthdate.year + year
        birthdate = birthdate.replace(year = year)
        if birthdate > today:
            delta -= 1
        return delta

p = Person('Dima', 'Ru', '2003-09-26')
print(p.calculate_age())
p = Person('Dima', 'Ru', '2004-03-31')
print(p.calculate_age())

