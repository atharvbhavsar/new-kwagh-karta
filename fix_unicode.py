with open('generate_demo_pdfs.py', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('\u2014', '-')
content = content.replace('\u2013', '-')
content = content.replace('\u20b9', 'Rs.')

with open('generate_demo_pdfs.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fixed unicode characters')
