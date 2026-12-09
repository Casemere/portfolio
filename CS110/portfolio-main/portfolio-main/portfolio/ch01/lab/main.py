import random

def main():
    weeks = 16
    print("Weeks:", weeks, type(weeks))
    classes = 5
    print("Classes:", classes, type(classes))
    tuition = 6000
    print("Tuition:", tuition, type(tuition))
    classes_per_week = 12
    print("Classes per week:", classes_per_week, type(classes_per_week))
    cost_per_week = (tuition / classes) / weeks
    print("Cost per week:", cost_per_week, type(cost_per_week))
    cost_per_class = (cost_per_week / classes_per_week)
    print("Cost per class:", cost_per_class, type(cost_per_class))
    games=["Bloons TD 6", "Cookie Clicker", "Minecraft", "Slay the Spire", "Darkest Dungeon"]
    print("Games:", games, type(games))
    random_choice = random.choice(games)
    print("The Randomly Selected Game is:", random_choice, type(random_choice))

#Execute Code
main()