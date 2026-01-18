import requests
from bs4 import BeautifulSoup
import re
import csv
from datetime import datetime

while True:
    date_str = input("please enter the date in this format: mm/dd/yyyy : ")

    try:
        date = datetime.strptime(date_str, "%m/%d/%Y").date()
        break
    except ValueError:
        print("Invalid date format. Use mm/dd/yyyy")

link = requests.get(f'https://www.yallakora.com/match-center?date={date}')

def main(link):
    page = link.content
    soup = BeautifulSoup(page , 'lxml')
    
    matches_details = []

    championships = soup.find_all('div',{'class':'matchCard'})

    def get_match_details(championships):
        championship_title = championships.contents[1].find('h2').text.strip()
        all_matches = championships.contents[3].find_all('div',{'class':'liItem'})
        number_of_matches = len(all_matches)

        for i in range(number_of_matches):
            # Get match channel
            channel_tag = championships.find('div', {'class':'channel'})
            channel = channel_tag.get_text(strip=True) if channel_tag else 'N/A'

            # Get match teams
            teamA = all_matches[i].find('div', {'class':'teamA'}).text.strip()
            teamB = all_matches[i].find('div', {'class':'teamB'}).text.strip()

            # Get match result
            match_result = all_matches[i].find('div', {'class':'MResult'}).find_all('span', {'class':'score'})
            score = f'{match_result[0].text.strip()} - {match_result[1].text.strip()}'

            # Get match status 
            match_status = all_matches[i].find('div', {'class':'matchStatus'}).text.strip()

            # Get match time 
            match_time = all_matches[i].find('span', {'class':'time'}).text.strip()

            # Add match info to match_details
            matches_details.append({
                'نوع البطولة': championship_title, 
                'قناة البث': channel, 
                'الفريق الاول': teamA, 
                'الفريق الثاني': teamB, 
                'نتيجة المبارة': score, 
                'حالة المبارة': match_status, 
                'وقت المباراة': match_time
            })
    
    for i in range(len(championships)):    
        get_match_details(championships[i])

    keys = matches_details[0].keys()

    with open('C:\My_Files\yallakora_scrape.csv', 'w' , encoding="utf-8-sig", newline="") as output_file :
        dict_writer = csv.DictWriter(output_file, keys)
        dict_writer.writeheader()
        dict_writer.writerows(matches_details)
        print('file created successfully')

main(link)