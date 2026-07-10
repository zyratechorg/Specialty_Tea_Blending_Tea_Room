import os
import glob

files = glob.glob('*.html')
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    content = content.replace('<i class="fa-solid fa-leaf"></i>Elysia', '<i class="fa-solid fa-mug-saucer"></i>Elysia')
    content = content.replace('<i class="fa-solid fa-leaf" style="margin-right: 8px; color: var(--aged-tea-leaf);"></i>Elysia', '<i class="fa-solid fa-mug-saucer" style="margin-right: 8px; color: var(--saffron-infusion);"></i>Elysia')
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
