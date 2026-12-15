class F():
    def __init__(self, capacity):
        self.capacity = capacity
        self.passengers = []
    def add_passengers(self, name):
        if not self.open_seats():
            return False
        self.passengers.append(name)
        return True
    def open_seats(self):
        return self.capacity - len(self.passengers)
Flight = F(3)
people = ["Harry", "Ron", "Hermione", "Ginny"]
for person in people:
    success = F.add_passengers(person)
    if success:
        print(f"Added {person} to flight successfully")
    else:
        print(f"No available seats for {person}")
print(p.x)
print(p.y)
