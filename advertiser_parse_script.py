from bs4 import BeautifulSoup
from pprint import pprint
import random

html_file = open('advertisers_using_your_activity_or_information.html')
soup = BeautifulSoup(html_file, 'html.parser')

random_select_amount = random.randint(50, 100)
advertisers = soup.find_all('div', class_='_2ph_ _a6-p')


pprint(advertisers)
print(random_select_amount)