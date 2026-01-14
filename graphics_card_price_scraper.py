import requests
from bs4 import BeautifulSoup
import re

url="https://mdcomputers.in/catalog/graphics-card"
resp=requests.get(url).text
soup=BeautifulSoup(resp,'lxml')

page_details=soup.find('div',class_='col-md-6 text-md-end mb-2')
page_count=page_details.text.split('(')
pages=int(page_count[1][0])
count=0
brand=set()

# for finding availabe brands in the page
for page in range(1,pages+1) :
    url=f"https://mdcomputers.in/catalog/graphics-card?page={page}"
    resp=requests.get(url).text
    soup=BeautifulSoup(resp,'lxml')
    products = soup.find_all('div', class_='product-wrapper')

    for search in products:
        title=search.find('h3',class_='product-entities-title')
        name=title.text.split(" ")
        brand.add(name[0].lower())
print("graphics card store",end='\n')
print(f"Available brands : ",brand)
user_inp=input("search the product : ")
found=False
for i in brand:
    if user_inp==i:
        found=True
        break
if found==False:
    print("Product not available")
    

# main logic
for page in range(1,pages+1) :
    url=f"https://mdcomputers.in/catalog/graphics-card?page={page}"
    resp=requests.get(url).text
    soup=BeautifulSoup(resp,'lxml')
    products = soup.find_all('div', class_='product-wrapper')

    for search in products:
        title=search.find('h3',class_='product-entities-title')
        if title and re.search(user_inp,title.text,re.IGNORECASE):
           price_tag = search.select_one('span.ins span.amount')
           print(f"Product: {title.text.strip()}")
           count=count+1
           if price_tag:
                print(f"Price: {price_tag.text.strip()}\n")
                
           else:
                print("Price: Not found\n")       
print(f"{count} products found.")       

    
    
  
