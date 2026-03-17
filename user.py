class User:
    def __init__(self, name, email):
        self.name=name
        self.email=email
        self.is_logged_in=False
    def login(self):
        if self.is_logged_in:
            self.is_logged_in=True
            return f"Welcome back {self.name.title()}, You're now logged in"
        else:
            return f"{self.name.title()} is already logged in."
        
test=User("success", "successlaw561@gmail.com")

print(f"{test.login()}\n")

test1=User("Melody", "melodio23@gmail.com")
print(f"Is {test1.name} logged in? {test1.is_logged_in}\n")     

print()


class Student:
    def __init__(self, name, id, gpa, major):
        self.name=name
        self.id=id
        self.gpa=gpa
        self.major=major
    def status(self):
        if self.gpa < 3.5:
            return f"Name: {self.name.title()}\nMajor: {self.major}\nStudent ID: {self.id}\nDean's list: No."
        else:
            return f"Name: {self.name.title()}\nMajor: {self.major}\nStudent ID: {self.id}\nGPA: {self.gpa}\nDean's list: Yes"

profile_1=Student("Success Lawrence", "001", 3.6, "Computer Enginerring")

print(profile_1.status())