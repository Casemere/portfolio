file = open("transcribe_words.txt", "w")

while True:
    text = input("Enter some text: ")

    if text == "":
        break

    file.write(text + "\n")

file.close()

print("Goodbye! Your transcription has been saved.")


