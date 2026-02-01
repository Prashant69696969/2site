
import re

try:
    with open('index.html', 'r') as f:
        content = f.read()

    # Fix altcha import: +esm -> +esm.js
    content = content.replace('altcha@1.2.0/+esm"', 'altcha@1.2.0/+esm.js"')
    content = content.replace('altcha@1.2.0/+esm\'', 'altcha@1.2.0/+esm.js\'')

    with open('index.html', 'w') as f:
        f.write(content)
    print("Success")
except Exception as e:
    print(f"Error: {e}")
