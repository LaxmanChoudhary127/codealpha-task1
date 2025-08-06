# Task 1: Web Scraping - Scrape book data from 'books.toscrape.com'
import requests
from bs4 import BeautifulSoup
import pandas as pd

book_data = []
url = 'http://books.toscrape.com/catalogue/page-{}.html'

for page in range(1, 6):  # scrape first 5 pages
    res = requests.get(url.format(page))
    soup = BeautifulSoup(res.text, 'html.parser')
    books = soup.find_all('article', class_='product_pod')

    for book in books:
        title = book.h3.a['title']
        price = book.find('p', class_='price_color').text[2:]
        rating = book.p['class'][1]
        book_data.append({'Title': title, 'Price (£)': price, 'Rating': rating})

# Save to CSV
scraped_df = pd.DataFrame(book_data)
scraped_df.to_csv('books_scraped.csv', index=False)

# Task 2: Exploratory Data Analysis (EDA) on scraped book data
import seaborn as sns
import matplotlib.pyplot as plt

# Convert Price to numeric
scraped_df['Price (£)'] = pd.to_numeric(scraped_df['Price (£)'])

# Rating to numeric
rating_map = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
scraped_df['Rating'] = scraped_df['Rating'].map(rating_map)

# Summary
print(scraped_df.describe())

# Histogram of Prices
plt.figure(figsize=(6, 4))
sns.histplot(scraped_df['Price (£)'], kde=True)
plt.title('Distribution of Book Prices')
plt.savefig('price_distribution.png')

# Count of Ratings
plt.figure(figsize=(6, 4))
sns.countplot(x='Rating', data=scraped_df)
plt.title('Book Ratings Count')
plt.savefig('ratings_count.png')

# Task 3: Data Visualization - Correlation Heatmap
plt.figure(figsize=(5, 4))
sns.heatmap(scraped_df.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.savefig('correlation_heatmap.png')

# Top 10 expensive books
top10 = scraped_df.sort_values(by='Price (£)', ascending=False).head(10)
plt.figure(figsize=(8, 4))
sns.barplot(x='Price (£)', y='Title', data=top10)
plt.title('Top 10 Most Expensive Books')
plt.tight_layout()
plt.savefig('top10_expensive_books.png')
