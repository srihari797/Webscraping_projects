import requests
from bs4 import BeautifulSoup
url="https://www.imdb.com/chart/top/"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}
resp=requests.get(url,headers=headers)

soup=BeautifulSoup(resp.text,"lxml")
count=0
ul=soup.find_all('ul',class_="ipc-metadata-list ipc-metadata-list--dividers-none sc-d24d5d37-0 hDHQeM alt_item_colors compact-list-view ipc-metadata-list--base")
print(f"{'Title':<60} {'Rating':<7} {'Votes':<10} {'Duration/MPAA':<15}")
print("-"*90)
for i in ul:
    li=i.find_all('li')
    
    for j in li:
        movie_name=j.h3.text
        movie_rating_star=j.find_all('span',class_="ipc-rating-star--rating")  #list
        movie_rating_vote=j.find_all('span',class_="ipc-rating-star--voteCount") #list
        movie_details=j.find_all('span',class_="sc-b4f120f6-7 hoOxkw cli-title-metadata-item")  #list
        
        for rating in movie_rating_star:
            rating_text=rating.text
        for vote in movie_rating_vote:
            votes_text=vote.text
        for det in movie_details:
            details_text=det.text    
      
        print(f" {movie_name:<60} {rating_text:<6} {votes_text:<10} {details_text:<15}")  


