import requests
from bs4 import BeautifulSoup
import csv
import pandas as pd

URL='https://realpython.github.io/fake-jobs/'

response = requests.get(URL)

print(response.status_code)

soup=BeautifulSoup(response.content,'html.parser')

cards=soup.find_all("div",class_="card-content")
jobs=[]
for card in cards:
    title=card.find("h2", class_="title is-5").text

    company=card.find("h3", class_="subtitle is-6 company").text

    location=card.find("p", class_="location").text.strip()

    links = card.find_all('a', class_='card-footer-item')
    details = links[0]['href']
    apply= links[1]['href']
    

    jobs_info={
            'title':title,
            'company':company,
            'location':location,
            'details':details,
            'apply':apply

        }
    jobs.append(jobs_info)

with open("jobs.csv","w",newline="",encoding='utf-8') as file:
    headers=['title','company','location','details', 'apply']
    writer=csv.DictWriter(file,fieldnames=headers)
    writer.writeheader()
    writer.writerows(jobs)
print("writing complete")

df=pd.read_csv('jobs.csv')
print(df.head())