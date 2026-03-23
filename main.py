import requests
from bs4 import BeautifulSoup


def parse():
    url = 'https://www.omgtu.ru/general_information/the-structure/the-department-of-university.php'
    page = requests.get(url)
    soup = BeautifulSoup(page.text, "html.parser")

    pagecontent = soup.find('div', id='pagecontent')
    departments = []
    items = pagecontent.find_all('li')

    for item in items:
        text = item.text.strip()
        departments.append(text)

    with open('omgtu_departments.txt', 'w', encoding='utf-8') as file:
        for dept in departments:
            file.write(dept + '\n')

parse()