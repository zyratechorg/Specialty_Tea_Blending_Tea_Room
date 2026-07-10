import os

dir_path = r"d:\OFFICE\LIVE\JUNE[16-06-26]\Specialty Tea Blending & Tea Room"
files = [f for f in os.listdir(dir_path) if f.endswith('.html')]
print(f'Found {len(files)} files')

for f in files:
    full_path = os.path.join(dir_path, f)
    with open(full_path, 'r', encoding='utf-8') as file:
        content = file.read()
    
    content = content.replace('fa-solid fa-leaf', 'fa-solid fa-mug-saucer')
    content = content.replace('fas fa-leaf', 'fas fa-mug-saucer')
    
    with open(full_path, 'w', encoding='utf-8') as file:
        file.write(content)
