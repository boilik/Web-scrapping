import requests
import bs4


KEYWORDS = ['дизайн', 'фото', 'web', 'python']
response = requests.get('https://habr.com/ru/articles/')

soup = bs4.BeautifulSoup(response.text, features='lxml')
articles = soup.find_all('article')

for article in articles:
    title_tag = article.find('h2')
    if not title_tag:
        continue
    title = title_tag.text.strip()
    link = title_tag.find('a')['href']
    date_tag = article.find('time')
    date = date_tag['datetime'] if date_tag else 'Без даты'
    preview = article.text.lower()  
    # Проверяем наличие ключевых слов
    if any(word.lower() in preview for word in KEYWORDS):
        print(f"{date} – {title} – {link}")