from bs4 import BeautifulSoup
from pprint import pprint
import random

html_file = open('advertisers_using_your_activity_or_information.html')
soup = BeautifulSoup(html_file, 'html.parser')

advertisers = soup.find_all('div', class_='_2ph_ _a6-p')

total_advertisers = len(advertisers)
advertisers_slice = random.sample(advertisers, 200)
modified_adv_slice = [item.text for item in advertisers_slice]

pprint(modified_adv_slice)