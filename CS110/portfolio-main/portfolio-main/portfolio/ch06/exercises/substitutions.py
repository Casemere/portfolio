import json

# Open news.txt and read its contents
news_file = open("news.txt", "r")
article = news_file.read()
news_file.close()

# Open subs.json and read the substitutions
subs_file = open("subs.json", "r")
substitutions = json.load(subs_file)
subs_file.close()

# Replace words in the article
for old_word, new_word in substitutions.items():
    article = article.replace(old_word, new_word)

# Create betternews.txt and write the new article
output_file = open("betternews.txt", "w")
output_file.write(article)
output_file.close()

print("Your better news article has been created!")
