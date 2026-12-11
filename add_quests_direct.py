"""Directly add quests to all tracks in tracks.py."""
import re

p = 'byteQuest/data/tracks.py'
s = open(p).read()

ADDITIONAL = {
    "html": [
        ("html-links-images", "Links and Images", "Add hyperlinks and images to pages.", 100, "Beginner", "link",
         "<a href=\"https://example.com\">Visit Example</a>\n<img src=\"photo.jpg\" alt=\"A photo\">",
         "Creates a link and an image tag with alt text.", "Which tag creates a hyperlink?",
         ["<link>", "<a>", "<href>", "<url>"], 1,
         "Add a link to Google and an image to your page."),
        ("html-lists", "HTML Lists", "Create ordered and unordered lists.", 100, "Beginner", "list",
         "<ul>\n  <li>Apple</li>\n  <li>Banana</li>\n</ul>\n<ol>\n  <li>First</li>\n  <li>Second</li>\n</ol>",
         "Shows a bulleted list and a numbered list.", "Which tag makes a bulleted list?",
         ["<ol>", "<ul>", "<list>", "<li>"], 1,
         "Create a bulleted list of 3 hobbies."),
        ("html-forms", "HTML Forms", "Collect user input with forms.", 125, "Beginner", "mail",
         "<form>\n  <input type=\"text\" name=\"username\">\n  <input type=\"submit\">\n</form>",
         "Creates a form with a text input and submit button.", "Which attribute names a form field?",
         ["id", "name", "class", "value"], 1,
         "Create a form that asks for an email address."),
    ],
    "css": [
        ("css-box-model", "CSS Box Model", "Understand margins, borders, and padding.", 100, "Beginner", "layout",
         "div {\n  margin: 10px;\n  border: 2px solid #a78bfa;\n  padding: 20px;\n}",
         "Applies margin, border, and padding to a div.", "Which property adds space inside a border?",
         ["margin", "padding", "spacing", "border"], 1,
         "Add padding and margin to a div."),
        ("css-flexbox", "CSS Flexbox", "Align items with Flexbox layout.", 125, "Beginner", "layout",
         "container {\n  display: flex;\n  justify-content: center;\n  align-items: center;\n}",
         "Centers items with flexbox.", "Which property centers items horizontally?",
         ["align-items", "justify-content", "flex-direction", "display"], 1,
         "Create a flex container that centers its children."),
        ("css-grid", "CSS Grid", "Build two-dimensional layouts with Grid.", 150, "Intermediate", "layout",
         "container {\n  display: grid;\n  grid-template-columns: 1fr 1fr 1fr;\n}",
         "Creates a 3-column grid.", "Which property defines grid columns?",
         ["grid-template-rows", "grid-template-columns", "grid-gap", "grid-area"], 1,
         "Create a grid with 3 equal columns."),
    ],
    "javascript": [
        ("js-functions", "JavaScript Functions", "Write reusable functions in JS.", 100, "Beginner", "blocks",
         "function greet(name) {\n  return \"Hello, \" + name;\n}\nconsole.log(greet(\"Methuka\"));",
         "Defines and calls a function.", "Which keyword defines a function?",
         ["func", "function", "def", "fn"], 1,
         "Write a function that returns a greeting."),
        ("js-events", "DOM Events", "Handle clicks and user events.", 125, "Beginner", "mouse-pointer",
         "button.addEventListener(\"click\", () => {\n  alert(\"Clicked!\");\n});",
         "Adds a click listener to a button.", "Which method adds an event listener?",
         ["addListener", "addEventListener", "onEvent", "bindEvent"], 1,
         "Add a click event to a button that shows an alert."),
        ("js-arrays", "JavaScript Arrays", "Work with arrays in JavaScript.", 100, "Beginner", "list",
         "const nums = [1, 2, 3];\nnums.push(4);\nconsole.log(nums.length);",
         "Creates an array, pushes an item, checks length.", "Which method adds to the end of an array?",
         ["add()", "push()", "insert()", "append()"], 1,
         "Create an array and add an item to it."),
    ],
}

# Map track slug to its quests variable name
QUESTS_VAR = {
    "html": "HTML_QUESTS",
    "css": "CSS_QUESTS",
    "javascript": "JS_QUESTS",
    "c": "C_QUESTS",
    "cpp": "CPP_QUESTS",
    "java": "JAVA_QUESTS",
    "rust": "RUST_QUESTS",
    "sql": "SQL_QUESTS",
    "git": "GIT_QUESTS",
    "algorithms": "DSA_QUESTS",
    "machine-learning": "ML_QUESTS",
    "artificial-intelligence": "AI_QUESTS",
    "pytorch": "PYTORCH_QUESTS",
    "numpy": "NUMPY_QUESTS",
    "web-dev": "WEBDEV_QUESTS",
    "game-dev": "GAME_QUESTS",
    "backend-dev": "BACKEND_QUESTS",
    "react": "REACT_QUESTS",
    "computer-science": "CS_QUESTS",
}


def lesson_text(slug, title, intro, code, explanation, question, options, correct, practical):
    opts = ", ".join(f'"{o}"' for o in options)
    return (f'            _lesson(\n'
            f'                slug="{slug}",\n'
            f'                title="{title}",\n'
            f'                introduction="{intro}",\n'
            f'                concepts=["{title} fundamentals."],\n'
            f'                code_examples=[{{\n'
            f'                    "code": "{code}",\n'
            f'                    "explanation": "{explanation}",\n'
            f'                }}],\n'
            f'                practical_examples="{practical}",\n'
            f'                common_mistakes=["Syntax error.", "Forgot to run the code."],\n'
            f'                knowledge_check={{\n'
            f'                    "question": "{question}",\n'
            f'                    "options": [{opts}],\n'
            f'                    "correct": {correct},\n'
            f'                    "explanation": "Review the example above.",\n'
            f'                }},\n'
            f'                order_index=0,\n'
            f'            ),')


def quest_text(slug, title, desc, xp, difficulty, icon, lessons):
    ln = ",\n".join(lessons)
    return (f'    _quest(\n'
            f'        slug="{slug}",\n'
            f'        title="{title}",\n'
            f'        description="{desc}",\n'
            f'        xp={xp},\n'
            f'        difficulty="{difficulty}",\n'
            f'        icon="{icon}",\n'
            f'        lessons=[\n{ln}\n'
            f'    ],\n'
            f'        order_index=0,\n'
            f'    ),')


for track_slug, quests in ADDITIONAL.items():
    var = QUESTS_VAR[track_slug]
    # Find the var assignment and its closing bracket
    pattern = rf'{var}\s*=\s*\[(.*?)\n\]'
    m = re.search(pattern, s, re.DOTALL)
    if not m:
        print(f"Could not find {var}")
        continue
    # Build new quests text
    new_quests = "\n".join(quest_text(slug, title, desc, xp, difficulty, icon,
                                       [lesson_text(f"{slug}-intro", title, "Introduction to " + title,
                                                     code, explanation, question, options, correct, practical)])
                           for slug, title, desc, xp, difficulty, icon, code, explanation, question, options, correct, practical in quests)
    # Insert before the closing bracket of the quests list
    s = s[:m.end() - 1] + "\n" + new_quests + "\n" + s[m.end() - 1:]
    print(f"Added {len(quests)} quests to {track_slug} ({var})")

open(p, 'w').write(s)
print("Done")
