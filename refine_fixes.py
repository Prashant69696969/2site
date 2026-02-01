
import re

try:
    with open('index.html', 'r') as f:
        content = f.read()

    # Make paths absolute
    def make_absolute(match):
        quote = match.group(1)
        path = match.group(2)
        if path.startswith('/'):
            return f'{quote}{path}'
        return f'{quote}/{path}'

    # Fix src="cdn..." -> src="/cdn..."
    content = re.sub(r'(src=["\'])(cdn\.jsdelivr\.net/)', make_absolute, content)
    content = re.sub(r'(href=["\'])(cdn\.jsdelivr\.net/)', make_absolute, content)
    
    # Fix import ... from "cdn..." -> from "/cdn..."
    content = re.sub(r'(from\s+["\'])(cdn\.jsdelivr\.net/)', make_absolute, content)
    content = re.sub(r'(import\s+["\'])(cdn\.jsdelivr\.net/)', make_absolute, content)

    # Fix src="assets..." -> src="/assets..."
    content = re.sub(r'(src=["\'])(assets/)', make_absolute, content)
    content = re.sub(r'(href=["\'])(assets/)', make_absolute, content)

    # Fix src="imagedelivery.net..." -> src="/imagedelivery.net..."
    content = re.sub(r'(src=["\'])(imagedelivery\.net/)', make_absolute, content)
    content = re.sub(r'(href=["\'])(imagedelivery\.net/)', make_absolute, content)

    # Disable Rocket Loader
    content = content.replace('src="/cdn-cgi/scripts/7d0fa10a/cloudflare-static/rocket-loader.min.js"', 'src="" data-disabled-rocket-loader="true"')
    content = content.replace('src="cdn-cgi/scripts/7d0fa10a/cloudflare-static/rocket-loader.min.js"', 'src="" data-disabled-rocket-loader="true"')

    with open('index.html', 'w') as f:
        f.write(content)
    print("Success")
except Exception as e:
    print(f"Error: {e}")
