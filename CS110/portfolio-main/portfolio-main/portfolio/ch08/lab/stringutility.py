class StringUtility:

    def __init__(self, string):
        self.string = string
    def __vowels__(self):
        return sum(1 for char in self.string if char.lower() in "aeiou")