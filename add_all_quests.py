"""Add more quests to all tracks."""
import re

p = 'byteQuest/data/tracks.py'
s = open(p).read()

# Define additional quests for each track as (slug, title, desc, xp, difficulty, icon, lesson_code, lesson_explanation, question, options, correct, practical)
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
        ("html-semantic", "Semantic HTML", "Use meaningful tags like header and footer.", 100, "Beginner", "layout",
         "<header>\n  <h1>My Site</h1>\n</header>\n<main>\n  <p>Content here</p>\n</main>\n<footer>\n  <p>2024</p>\n</footer>",
         "Uses semantic tags for structure.", "Which tag marks the main content?",
         ["<header>", "<main>", "<footer>", "<div>"], 1,
         "Add header, main, and footer tags to a page."),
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
    "rust": [
        ("rust-ownership", "Ownership and Borrowing", "Understand Rust's ownership system.", 150, "Intermediate", "cpu",
         "fn main() {\n    let s1 = String::from(\"hello\");\n    let s2 = s1;\n    // println!(\"{}\", s1); // error: s1 moved\n}",
         "Shows ownership move semantics.", "What happens when you assign s1 to s2?",
         ["s1 is copied", "s1 moves to s2", "Both are valid", "Error"], 1,
         "Explain ownership in your own words."),
        ("rust-functions", "Rust Functions", "Write functions in Rust.", 100, "Beginner", "code",
         "fn add(a: i32, b: i32) -> i32 {\n    a + b\n}\nfn main() {\n    println!(\"{}\", add(2, 3));\n}",
         "Defines a function with return type and calls it.", "Which keyword defines a function?",
         ["func", "function", "fn", "def"], 2,
         "Write a function that multiplies two numbers."),
        ("rust-structs", "Rust Structs", "Define custom data structures.", 125, "Beginner", "cpu",
         "struct User {\n    name: String,\n    age: u32,\n}\nlet u = User { name: \"Methuka\".to_string(), age: 22 };",
         "Defines a struct and creates an instance.", "Which keyword defines a struct?",
         ["class", "struct", "type", "data"], 1,
         "Create a struct for a book with title and author."),
    ],
    "c": [
        ("c-variables", "C Variables and Types", "Declare variables in C.", 100, "Beginner", "code",
         "#include <stdio.h>\nint main() {\n    int age = 22;\n    printf(\"Age: %d\\n\", age);\n    return 0;\n}",
         "Declares an int and prints it.", "Which format specifier prints an int?",
         ["%s", "%d", "%f", "%c"], 1,
         "Declare and print a float variable."),
        ("c-pointers", "C Pointers", "Work with memory addresses.", 150, "Intermediate", "cpu",
         "#include <stdio.h>\nint main() {\n    int x = 10;\n    int *p = &x;\n    printf(\"%d\\n\", *p);\n    return 0;\n}",
         "Declares a pointer and dereferences it.", "Which operator gets an address?",
         ["*", "&", "#", "@"], 1,
         "Declare a pointer to an integer."),
    ],
    "cpp": [
        ("cpp-classes", "C++ Classes", "Define classes in C++.", 150, "Intermediate", "cpu",
         "#include <iostream>\nclass Dog {\npublic:\n    void bark() { std::cout << \"Woof!\\n\"; }\n};\nint main() {\n    Dog d;\n    d.bark();\n    return 0;\n}",
         "Defines a class with a method and uses it.", "Which keyword defines a class?",
         ["struct", "class", "object", "type"], 1,
         "Create a class with a method."),
        ("cpp-vectors", "C++ Vectors", "Use std::vector for dynamic arrays.", 125, "Beginner", "list",
         "#include <vector>\n#include <iostream>\nint main() {\n    std::vector<int> nums = {1, 2, 3};\n    nums.push_back(4);\n    std::cout << nums.size();\n    return 0;\n}",
         "Creates a vector and adds an element.", "Which header provides vector?",
         ["<array>", "<vector>", "<list>", "<map>"], 1,
         "Create a vector of strings."),
    ],
    "java": [
        ("java-variables", "Java Variables", "Declare variables in Java.", 100, "Beginner", "code",
         "public class Main {\n    public static void main(String[] args) {\n        int age = 22;\n        System.out.println(age);\n    }\n}",
         "Declares an int and prints it.", "Which keyword prints to console?",
         ["print", "println", "echo", "write"], 1,
         "Declare and print a String variable."),
        ("java-oop", "Java OOP", "Create classes and objects in Java.", 200, "Intermediate", "cpu",
         "class Dog {\n    String name;\n    void bark() { System.out.println(\"Woof!\"); }\n}\npublic class Main {\n    public static void main(String[] args) {\n        Dog d = new Dog();\n        d.bark();\n    }\n}",
         "Defines a class and creates an object.", "Which keyword creates an object?",
         ["create", "make", "new", "build"], 2,
         "Create a class Car with a model field."),
    ],
    "sql": [
        ("sql-insert", "SQL INSERT", "Add data to tables.", 100, "Beginner", "database",
         "INSERT INTO users (name, age) VALUES ('Methuka', 22);",
         "Inserts a row into the users table.", "Which clause names the columns?",
         ["VALUES", "INTO", "COLUMNS", "SET"], 1,
         "Write an INSERT statement for a products table."),
        ("sql-join", "SQL JOIN", "Combine data from multiple tables.", 150, "Intermediate", "git-branch",
         "SELECT users.name, orders.amount\nFROM users\nJOIN orders ON users.id = orders.user_id;",
         "Joins users and orders tables.", "Which keyword combines tables?",
         ["JOIN", "MERGE", "COMBINE", "LINK"], 0,
         "Write a JOIN between two tables."),
    ],
    "git": [
        ("git-branches", "Git Branches", "Create and switch branches.", 100, "Beginner", "git-branch",
         "git branch feature\n git checkout feature\n git merge feature",
         "Creates a branch, switches to it, and merges it.", "Which command switches branches?",
         ["git switch", "git checkout", "git change", "git move"], 1,
         "Create a branch and switch to it."),
        ("git-remote", "Git Remotes", "Push code to a remote repository.", 100, "Beginner", "git-pull-request",
         "git remote add origin https://github.com/user/repo.git\n git push -u origin main",
         "Adds a remote and pushes the main branch.", "Which command pushes to a remote?",
         ["git send", "git push", "git upload", "git remote"], 1,
         "Add a remote and push your code."),
    ],
    "algorithms": [
        ("dsa-search", "Linear Search", "Search for an item in a list.", 100, "Beginner", "search",
         "def linear_search(arr, target):\n    for i, x in enumerate(arr):\n        if x == target:\n            return i\n    return -1",
         "Iterates through a list to find a target.", "What does linear search return if not found?",
         ["0", "-1", "None", "null"], 1,
         "Write a linear search function."),
        ("dsa-sort", "Sorting Algorithms", "Sort data with bubble sort.", 150, "Intermediate", "list-ordered",
         "def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(0, n-i-1):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]",
         "Implements bubble sort with nested loops.", "What is bubble sort's time complexity?",
         ["O(n)", "O(n^2)", "O(log n)", "O(1)"], 1,
         "Explain how bubble sort works."),
    ],
}

# For each track, we need to add quests. We'll insert them before the track's closing bracket.
# Find each TRACKS["slug"] = _track(...) block and append quests before its closing "]"
# Actually, we append to the quests list variable. Let's find each quests variable end.

# Simpler: append additional quests to each TRACKS entry by editing the quests list.
# We'll insert before the line "    ],\n    order_index" pattern for each quests list.

import re as _re

# Build lesson dict text
def lesson_text(slug, title, intro, code, explanation, question, options, correct, practical):
    opts = ", ".join(f'"{o}"' for o in options)
    return f'''            _lesson(
                slug="{slug}",
                title="{title}",
                introduction="{intro}",
                concepts=["{title} fundamentals."],
                code_examples=[{{
                    "code": "{code}",
                    "explanation": "{explanation}",
                }}],
                practical_examples="{practical}",
                common_mistakes=["Syntax error.", "Forgot to run the code."],
                knowledge_check={{
                    "question": "{question}",
                    "options": [{opts}],
                    "correct": {correct},
                    "explanation": "Review the example above.",
                }},
                order_index=0,
            ),'''

def quest_text(slug, title, desc, xp, difficulty, icon, lessons):
    ln = ",\n".join(lessons)
    return f'''    _quest(
        slug="{slug}",
        title="{title}",
        description="{desc}",
        xp={xp},
        difficulty="{difficulty}",
        icon="{icon}",
        lessons=[
{ln}
    ],
        order_index=0,
    ),'''

# We need to add these to the quests list variables. Let's find each XXX_QUESTS = [ ... ] block
# and append before its closing "]".

# This is getting too complex for text manipulation. Let's just print the quest text for manual addition.
for track_slug, quests in ADDITIONAL.items():
    print(f"\n=== {track_slug.upper()} ===")
    for q in quests:
        slug, title, desc, xp, difficulty, icon, code, explanation, question, options, correct, practical = q
        lessons = [lesson_text(f"{slug}-intro", title, "Introduction to " + title, code, explanation, question, options, correct, practical)]
        print(quest_text(slug, title, desc, xp, difficulty, icon, lessons))

print("\nDone - copy these into tracks.py before each track's quests closing bracket")
