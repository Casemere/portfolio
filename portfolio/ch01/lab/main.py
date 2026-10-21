import random
weeks = 16
classes = 5
tuition = 6000
classes_per_week = 12
cost_per_week = (tuition / classes) / weeks
cost_per_class = (cost_per_week / classes_per_week)
print("Cost per class:", cost_per_class, type(cost_per_class))
print("Cost per week:", cost_per_week, type(cost_per_week))
print("Tuition:", tuition, type(tuition))
print("Classes:", classes, type(classes))
print("Weeks:", weeks, type(weeks))
print("Classes per week:", classes_per_week, type(classes_per_week))

games=["Bloons TD 6", "Cookie Clicker", "Minecraft", "Slay the Spire"]
random_choice = random.choice(games)
print("The Randomly Selected Game is:", random_choice, type(random_choice))