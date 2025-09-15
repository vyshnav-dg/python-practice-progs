import urllib.request
from bs4 import BeautifulSoup

with urllib.request.urlopen("https://pypi.org/project/beautifulsoup4/") as f:
    resp = f.read()

soup =BeautifulSoup(resp, 'html.parser')
print(soup.get_text("\n", strip=True))
