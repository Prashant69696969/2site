
import re

try:
    with open('index.html', 'r') as f:
        content = f.read()

    # Fix toastify src
    content = content.replace('src="cdn.jsdelivr.net/npm/toastify-js"', 'src="cdn.jsdelivr.net/npm/toastify.js"')

    # Fix script types
    content = re.sub(r'type="[a-zA-Z0-9]+-text/javascript"', 'type="text/javascript"', content)
    content = re.sub(r'type="[a-zA-Z0-9]+-module"', 'type="module"', content)

    with open('index.html', 'w') as f:
        f.write(content)
    print("Success")
except Exception as e:
    print(f"Error: {e}")
