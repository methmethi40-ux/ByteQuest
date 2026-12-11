import re

p = 'byteQuest/data/tracks.py'
s = open(p).read()

# Find and fix HTML code strings that contain unescaped double quotes
# The pattern matches "code": "..." where ... contains HTML with double quotes
def fix_code_string(match):
    code_content = match.group(1)
    # Escape double quotes inside the code string
    fixed = code_content.replace('"', '\\"')
    return f'"code": "{fixed}"'

# Replace patterns like "code": "<a href="https://...">
# We need to find code strings that contain unescaped double quotes (HTML tags)
# This is tricky with regex. Let me find specific problematic lines.

# Fix the known problematic HTML code examples
s = s.replace(
    '"code": "<a href="https://example.com">Visit Example</a>\n<img src="photo.jpg" alt="A photo">",',
    '"code": "\\&lt;a href=\\&quot;https://example.com\\&quot;\\&gt;Visit Example\\&lt;/a\\&gt;\\n\\&lt;img src=\\&quot;photo.jpg\\&quot; alt=\\&quot;A photo\\&quot;\\&gt;",'
)

open(p, 'w').write(s)
print("done")
