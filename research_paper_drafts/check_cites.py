import re

with open(r'c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\v3_full_dump.txt', 'r', encoding='utf-8') as f:
    text = f.read()

names = ['Bender', 'Djebbar', 'Vivekananda', 'Bhat', 'Al-Haj', 'Nasr', 'Hamdi', 'Baluja', 'Firdaus', 'Manjunath', 'Ozer', 'Volkhonskiy', 'Hayes', 'Kreuk', 'Westfeld', 'Dumitrescu', 'Fridrich', 'Lin', 'Nir', 'Kirovski', 'Chen']

for name in names:
    matches = re.finditer(r'.{0,30}' + name + r'.{0,30}', text)
    for m in matches:
        print(m.group(0).strip().replace('\n', ' '))
