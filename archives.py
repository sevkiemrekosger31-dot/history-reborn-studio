"""Curated institutional supplements. Never follow model-provided URLs."""
from html.parser import HTMLParser
import re

import requests

NPS = {
    'trail of tears': 'articles/000/introduction-transportation-during-the-cherokee-removal-1837-1839.htm',
    'oregon trail': 'articles/000/traveling-emigrant-trails.htm',
    'transcontinental railroad': 'gosp/learn/historyculture/chinese-labor-and-the-iron-road.htm',
    'pony express': 'poex/learn/historyculture/the-first-ride.htm',
    'selma, alabama': 'semo/learn/historyculture/index.htm',
    'bus boycott': 'articles/montgomery-bus-boycott.htm',
    'civilian conservation corps': 'thro/learn/historyculture/civilian-conservation-corps.htm',
}

class Paragraphs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.words = None

    def handle_starttag(self, tag, attrs):
        if tag == 'p':
            self.words = []
        if tag in ('script','style','nav','footer'):
            self.words = None

    def handle_data(self, data):
        if self.words is not None:
            self.words.append(data)

    def handle_endtag(self, tag):
        if tag == 'p' and self.words is not None:
            value = ' '.join(''.join(self.words).split())
            if len(value)>=65:
                self.rows.append(value)
            self.words = None

def supplement(topic,headers):
    key=next((k for k in NPS if k in topic.casefold()),None)
    if not key:
        return []
    url='https://www.nps.gov/'+NPS[key]
    try:
        response=requests.get(url,timeout=10,headers=headers,allow_redirects=False)
        if response.status_code!=200:
            return []
        parser=Paragraphs()
        parser.feed(response.content.decode('utf-8','replace'))
        body='\n'.join(parser.rows)
        if len(body)<350 or not re.search(r'\b(?:18|19)\d\d\b|emigrants|wagons|riders',body,re.I):
            return []
        return [dict(url=url,title='National Park Service — '+key.title(),extract=body)]
    except requests.RequestException:
        print('::warning::Institutional page unavailable. Require support from the remaining sources.')
        return []
