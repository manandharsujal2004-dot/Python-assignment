from bs4 import BeautifulSoup
import requests
import json
import time

session = requests.Session()
HEADERS = {"User-Agent": "Mozilla/5.0"}
all_articles = []
KEYWORD=["election","voter","vote","ballor"]

def main():
    keyword = KEYWORD 
    kathmandu_post_scrape(keyword)
    onlinekhabar_scrape(keyword)
    himalayan_times_scrape(keyword)
    
    with open("all_articles.json", "w", encoding="utf-8") as f:
        json.dump(all_articles, f, indent=4, ensure_ascii=False)
    
    print(f"\nArticles found for '{keyword}':\n{'-'*100}")
    if not all_articles:
        print("No articles found.")
        return
    
    for article in all_articles:
        print("Source:", article["source"])
        print("Title:", article["title"])
        print("Link:", article["link"])
        print("-"*100)

def kathmandu_post_scrape(keyword):
    url = "https://kathmandupost.com/politics"
    html = requests.get(url, headers=HEADERS).text
    soup = BeautifulSoup(html, "html.parser")
    
    block = soup.find('div', class_='block--morenews')
    if not block:
        return
    articles = block.find_all('article', class_='article-image')
    
    for article in articles[:10]:
        title_tag = article.find('h3')
        title = title_tag.text.strip() if title_tag else "No title"
        author_tag = article.find('span', class_='article-author')
        author = author_tag.text.strip() if author_tag else "No author"
        link_tag = article.find('a')
        link = f"https://kathmandupost.com{link_tag['href']}" if link_tag else "No link"
        
        if any(k.lower() in title.lower() for k in keyword):
            all_articles.append({
                "source": "Kathmandu Post",
                "title": title,
                "link": link
            })
    time.sleep(1) 

def onlinekhabar_scrape(keyword):
    url = "https://english.onlinekhabar.com/category/political"
    html = requests.get(url, headers=HEADERS).text
    soup = BeautifulSoup(html, "html.parser")
    
    articles = soup.find_all('div', class_='ok-post-contents')
    
    for article in articles[:10]:
        title_tag = article.find('h2')
        title = title_tag.text.strip() if title_tag else "No title"
        time_tag = article.find('span', class_='ok-post-hours')
        time_text = time_tag.find('span').text.strip() if time_tag else "No time"
        link_tag = article.find('a')
        link = link_tag['href'] if link_tag else "No link"
        
        if any(k.lower() in title.lower() for k in keyword):
            all_articles.append({
                "source": "Online Khabar",
                "title": title,
                "link": link
            })
    time.sleep(1)

def himalayan_times_scrape(keyword):
    url = "https://thehimalayantimes.com"
    html = requests.get(url, headers=HEADERS).text
    soup = BeautifulSoup(html, "html.parser")
    
    articles = soup.find_all('div', class_='items col-md-4')
    
    for article in articles[:10]:
        title_tag = article.find('span', class_='main-title')
        title = title_tag.text.strip() if title_tag else "No title"
        time_tag = article.find('span', class_='time-stamp')
        time_text = time_tag.text.strip() if time_tag else "No time"
        link_tag = article.find('a')
        link = link_tag['href'] if link_tag else "No link"
        
        if any(k.lower() in title.lower() for k in keyword):
            all_articles.append({
                "source": "Himalayan Times",
                "title": title,
                "link": link
            })
    time.sleep(1)

if __name__ == "__main__":
    main()
