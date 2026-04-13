import re

with open('projekte.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace inline styled divs with project-card
content = re.sub(
    r'<div style="background-color: #1a1a1a; padding: 25px; border-radius: 8px; margin-bottom: 30px;">',
    r'<div class="project-card">',
    content
)

# Replace inline styled h4 with project-title
content = re.sub(
    r'<h4 style="color: #ffffff; margin-top: 0; font-size: 1.5em;">',
    r'<h4 class="project-title">',
    content
)

# Optional: Add animation class to sections/containers
content = content.replace(
    '<section id="projekte-detail">',
    '<section id="projekte-detail" class="fade-in-up">'
)

with open('projekte.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated projekte.html")
