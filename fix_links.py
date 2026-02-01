
import sys
import re

replacements = [
    ('https://cdn.jsdelivr.net/', 'cdn.jsdelivr.net/'),
    ('https://cdnjs.cloudflare.com/', 'cdnjs.cloudflare.com/'),
    ('https://fonts.gstatic.com/', 'fonts.gstatic.com/'),
    ('https://imagedelivery.net/', 'imagedelivery.net/'),
    ('/public"', '/public.html"'),
    ('https://resellme.xyz/', '/'),
    ('"/assets/', '"assets/')
]

try:
    with open('index.html', 'r') as f:
        content = f.read()

    # Special regex-like replacement for fonts.googleapis.com
    content = re.sub(r'https://fonts\.googleapis\.com/css2\?[^"]*', 'fonts.googleapis.com/css2.css', content)

    for old, new in replacements:
        content = content.replace(old, new)

    with open('index.html', 'w') as f:
        f.write(content)
    print("Success")
except Exception as e:
    print(f"Error: {e}")
