import requests

query = input("What type of news are you interested in today? ")
api = "3fcd7852a0a5401f9d6bf1d28b10fe15"

url = f"https://newsapi.org/v2/everything?q={query}&from=2025-07-19&sortBy=publishedAt&apiKey={api}"

print(url)
r = requests.get(url)

data = r.json()
articles = data["articles"]

for index, article in enumerate(articles):
    print(index + 1, article["title"], article["url"])
    print("\n******************************************\n")
