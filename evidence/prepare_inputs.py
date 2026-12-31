"""Prepare the two sets of input files from local, versioned articles. No inference."""
from pathlib import Path
import csv
import hashlib
import re
import sys

def rebuild(resources, output):
    from bs4 import BeautifulSoup
    base = Path(__file__).resolve().parent
    output.mkdir(parents=True, exist_ok=False)
    with (base / 'records.csv').open(encoding='utf-8', newline='') as source:
        records = list(csv.DictReader(source))
    with (base / 'recoding.csv').open(encoding='utf-8', newline='') as source:
        audit = list(csv.DictReader(source))
    assert [x['id'] for x in audit] == [x['id'] for x in records]
    for label in 'AB':
        order = sorted(audit, key=lambda x: int(x['position_' + label]))
        (output / (label + '.order')).write_text(' '.join(x['id'] for x in order) + '\n', encoding='utf-8')
    protocol = (base / 'recoding.md').read_text(encoding='utf-8').split('~~~text\n',1)[1].split('\n~~~',1)[0]
    (output / 'protocol.txt').write_text(protocol + '\n', encoding='utf-8')
    names = 'id method variant protocol metric design_source test_source'.split()
    with (output / 'inputs.tsv').open('w',encoding='utf-8',newline='') as table:
        print(*names, sep='\t', file=table)
        for row in records:
            print(*(row[k] for k in names), sep='\t', file=table)
    for row, log in zip(records, audit):
        method = row['id']
        html = (resources / (method + '.html')).read_text(encoding='utf-8')
        version = row['version'].split('/')[-1]
        if not re.search(r'href="(?:https?://arxiv.org)?/abs/' + re.escape(version) + '"', html[:20000]):
            raise ValueError('Unexpected paper version for ' + method)
        soup = BeautifulSoup(html, 'lxml')
        for eq in soup.find_all('math'):
            eq.replace_with(' ' + eq.get('alttext','') + ' ')
        parts = []
        for el in soup.find_all(['p', 'h2', 'h3', 'h4', 'h5', 'h6', 'figcaption', 'tr']):
            if el.find_parent(class_='ltx_bibliography') or el.find_parent('tr'):
                continue
            text = ' '.join(el.get_text(' ',strip=True).split())
            if text:
                ref = el if el.has_attr('id') else el.find_parent(id=True)
                key = ref['id'] if ref else '-'
                parts.append(f'[{key}] {text}\n')
        section = soup.find(id=row['design_source'].split('#')[1])
        passage = ' '.join(section.get_text(' ', strip=True).split()) + '\n'
        for ext, text in [('focus', passage), ('txt', ''.join(parts))]:
            data = text.encode('utf-8')
            (output / (method + '.' + ext)).write_bytes(data)
            if hashlib.sha256(data).hexdigest() != log[ext + '_sha256']:
                print('Input text changed:', method, ext)
    code = (resources / '18.py').read_bytes()
    if hashlib.sha256(code).hexdigest() != 'fc1789addd9aac604f21c5596314915566a9bc1ba8495f0a363e6b10c93f60cd':
        raise ValueError('The supplied UCM file has changed')
    (output / '18.py').write_bytes(code)

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('Usage: python prepare_inputs.py LOCAL_SOURCES NEW_DIRECTORY')
    rebuild(Path(sys.argv[1]), Path(sys.argv[2]))
