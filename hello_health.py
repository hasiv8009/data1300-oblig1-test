from datetime import datetime
def get_part_of_day():
    current_hour = datetime.now().hour
    if current_hour < 12:
        return "morning"
    elif current_hour < 18:
        return "afternoon"
    return "evening"

print("Health app setup complete!")

while True:
    name = input("Please enter your name: ")
    if len(name) > 0:
        break

print(f"Good {get_part_of_day()}, {name}!")