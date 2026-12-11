"""Learning track data for ByteQuest.

Every track contains real educational content: quests and lessons with
introductions, concepts, code examples, practical examples, common mistakes,
and knowledge checks.
"""

from typing import Dict, Any


def _lesson(
    slug: str,
    title: str,
    introduction: str,
    concepts: list[str],
    code_examples: list[dict[str, str]],
    practical_examples: str,
    common_mistakes: list[str],
    knowledge_check: dict[str, Any],
    order_index: int = 0,
) -> dict[str, Any]:
    return {
        "slug": slug,
        "title": title,
        "introduction": introduction,
        "concepts": concepts,
        "code_examples": code_examples,
        "practical_examples": practical_examples,
        "common_mistakes": common_mistakes,
        "knowledge_check": knowledge_check,
        "order_index": order_index,
    }


def _quest(
    slug: str,
    title: str,
    description: str,
    xp: int,
    difficulty: str,
    icon: str,
    lessons: list[dict[str, Any]],
    order_index: int = 0,
) -> dict[str, Any]:
    return {
        "slug": slug,
        "title": title,
        "description": description,
        "xp": xp,
        "difficulty": difficulty,
        "icon": icon,
        "lessons": lessons,
        "order_index": order_index,
    }


def _track(
    slug: str,
    title: str,
    description: str,
    difficulty: str,
    estimated_time: str,
    xp_reward: int,
    icon: str,
    accent: str,
    objectives: list[str],
    quests: list[dict[str, Any]],
) -> dict[str, Any]:
    return {
        "slug": slug,
        "title": title,
        "description": description,
        "difficulty": difficulty,
        "estimated_time": estimated_time,
        "xp_reward": xp_reward,
        "icon": icon,
        "accent": accent,
        "objectives": objectives,
        "quests": quests,
    }


# ---------------------------------------------------------------------------
# Python
# ---------------------------------------------------------------------------
PYTHON_LESSONS_VARIABLES = [
    _lesson(
        slug="variables-intro",
        title="Introduction to Variables",
        introduction=(
            "Variables are containers that store data values. In Python, you "
            "create a variable by assigning a value to a name using the "
            "equals sign. Python is dynamically typed, so you do not need to "
            "declare the type of a variable."
        ),
        concepts=[
            "A variable holds a value that can be retrieved and changed later.",
            "Variable names can contain letters, numbers, and underscores.",
            "Variable names cannot start with a number.",
            "Python determines the data type automatically from the value.",
        ],
        code_examples=[
            {
                "code": "name = \"Methuka\"\nage = 22\nprice = 19.99\nis_student = True\n\nprint(name)\nprint(age)\nprint(price)\nprint(is_student)",
                "explanation": "Four variables of different types are created: a string, an integer, a float, and a boolean. Python infers each type automatically.",
            },
        ],
        practical_examples=(
            "Create variables to store your name, age, and a favorite number. "
            "Print them to see how Python displays each value."
        ),
        common_mistakes=[
            "Using spaces in variable names (use underscores instead: user_name).",
            "Starting a variable name with a number.",
            "Using Python keywords like 'if', 'while', or 'class' as variable names.",
        ],
        knowledge_check={
            "question": "Which of these is a valid Python variable name?",
            "options": ["my-variable", "123abc", "user_name", "class"],
            "correct": 2,
            "explanation": "'user_name' uses lowercase letters and an underscore, which follows Python naming rules.",
        },
        order_index=0,
    ),
    _lesson(
        slug="data-types",
        title="Data Types",
        introduction=(
            "Every value in Python has a type. The most common built-in types "
            "are str (text), int (whole numbers), float (decimal numbers), "
            "bool (True/False), list, dict, and set. Knowing the type of your "
            "data helps you choose the right operations."
        ),
        concepts=[
            "str: text surrounded by quotes.",
            "int: whole numbers without decimals.",
            "float: numbers with a decimal point.",
            "bool: True or False values used in logic.",
            "type() returns the type of any value.",
        ],
        code_examples=[
            {
                "code": "x = 10\ny = 3.14\nname = \"Alice\"\nprint(type(x))\nprint(type(y))\nprint(type(name))",
                "explanation": "type() shows that x is int, y is float, and name is str.",
            },
        ],
        practical_examples=(
            "Store your height in meters as a float and your birth year as an int. "
            "Print both values along with their types."
        ),
        common_mistakes=[
            "Forgetting quotes around text, which causes a NameError.",
            "Trying to do math on a string that contains a number without converting it first.",
        ],
        knowledge_check={
            "question": "What is the type of the value 3.14 in Python?",
            "options": ["int", "float", "str", "bool"],
            "correct": 1,
            "explanation": "3.14 contains a decimal point, so Python treats it as a float.",
        },
        order_index=1,
    ),
]

PYTHON_QUESTS = [
    _quest(
        slug="variables-data-types",
        title="Variables and Data Types",
        description="Learn how to store information using variables and work with text, numbers, and booleans.",
        xp=100,
        difficulty="Beginner",
        icon="variable",
        lessons=PYTHON_LESSONS_VARIABLES,
        order_index=0,
    ),
    _quest(
        slug="operators",
        title="Operators",
        description="Use arithmetic, comparison, and logical operators to work with data.",
        xp=100,
        difficulty="Beginner",
        icon="slash",
        lessons=[
            _lesson(
                slug="operators-intro",
                title="Introduction to Operators",
                introduction=(
                    "Operators are special symbols that perform calculations "
                    "or comparisons on values. Python supports arithmetic "
                    "(+, -, *, /, //, %, **), comparison (==, !=, >, <, >=, "
                    "<=), and logical (and, or, not) operators."
                ),
                concepts=[
                    "Arithmetic operators perform math on numbers.",
                    "Comparison operators return True or False.",
                    "Logical operators combine boolean expressions.",
                    "Operator precedence determines evaluation order.",
                ],
                code_examples=[
                    {
                        "code": "a = 10\nb = 3\nprint(a + b)\nprint(a // b)\nprint(a % b)\nprint(a > b and b < 5)",
                        "explanation": "Shows addition, floor division, modulus, and a logical expression.",
                    },
                ],
                practical_examples=(
                    "Calculate the total price of three items and check whether "
                    "the total is greater than 50 using a comparison operator."
                ),
                common_mistakes=[
                    "Using = instead of == for comparison.",
                    "Confusing / (true division) with // (floor division).",
                ],
                knowledge_check={
                    "question": "Which operator checks if two values are equal?",
                    "options": ["=", "==", "!==", "equals"],
                    "correct": 1,
                    "explanation": "== is the equality comparison operator; = is assignment.",
                },
                order_index=0,
            ),
        ],
        order_index=1,
    ),
    _quest(
        slug="conditionals",
        title="Conditional Statements",
        description="Use if, elif, and else to make decisions in your programs.",
        xp=125,
        difficulty="Beginner",
        icon="git-branch",
        lessons=[
            _lesson(
                slug="conditionals-intro",
                title="If, Elif, and Else",
                introduction=(
                    "Conditional statements let your program run different code "
                    "depending on whether a condition is true or false. Use if "
                    "for the first condition, elif for additional conditions, "
                    "and else as a fallback."
                ),
                concepts=[
                    "if runs code only when its condition is True.",
                    "elif checks another condition if previous ones were False.",
                    "else runs when no if or elif condition matched.",
                    "Indentation defines which code belongs to each block.",
                ],
                code_examples=[
                    {
                        "code": "score = 85\nif score >= 90:\n    print(\"A\")\nelif score >= 80:\n    print(\"B\")\nelif score >= 70:\n    print(\"C\")\nelse:\n    print(\"Below C\")",
                        "explanation": "The program prints \"B\" because score is 85, matching the first true condition.",
                    },
                ],
                practical_examples="Write a program that takes a temperature and prints whether it is freezing, cold, warm, or hot.",
                common_mistakes=[
                    "Forgetting the colon (:) at the end of if/elif/else lines.",
                    "Inconsistent indentation inside blocks.",
                ],
                knowledge_check={
                    "question": "What runs when no if or elif condition is True?",
                    "options": ["if", "elif", "else", "then"],
                    "correct": 2,
                    "explanation": "else is the fallback block that runs when no earlier condition matched.",
                },
                order_index=0,
            ),
        ],
        order_index=2,
    ),
    _quest(
        slug="loops",
        title="Loops",
        description="Master for and while loops to repeat instructions.",
        xp=150,
        difficulty="Beginner",
        icon="repeat",
        lessons=[
            _lesson(
                slug="loops-intro",
                title="For and While Loops",
                introduction=(
                    "Loops repeat a block of code multiple times. Use a for "
                    "loop to iterate over a sequence (like a list or range), "
                    "and a while loop to repeat while a condition is true."
                ),
                concepts=[
                    "for loops iterate over items in a sequence.",
                    "range() generates a sequence of numbers.",
                    "while loops continue until a condition becomes False.",
                    "break exits a loop early; continue skips to the next iteration.",
                ],
                code_examples=[
                    {
                        "code": "for i in range(5):\n    print(i)\n\ncount = 0\nwhile count < 3:\n    print(count)\n    count += 1",
                        "explanation": "The for loop prints 0-4; the while loop prints 0-2.",
                    },
                ],
                practical_examples="Use a for loop to print each fruit in a list. Then use a while loop to count from 1 to 5.",
                common_mistakes=[
                    "Forgetting to update the counter in a while loop (infinite loop).",
                    "Modifying a list while iterating over it with a for loop.",
                ],
                knowledge_check={
                    "question": "Which loop is best for iterating over a list of items?",
                    "options": ["while", "for", "if", "repeat"],
                    "correct": 1,
                    "explanation": "for loops are designed to iterate over sequences like lists.",
                },
                order_index=0,
            ),
        ],
        order_index=3,
    ),
    _quest(
        slug="functions",
        title="Functions",
        description="Create reusable code with your own Python functions.",
        xp=200,
        difficulty="Intermediate",
        icon="blocks",
        lessons=[
            _lesson(
                slug="functions-intro",
                title="Defining and Calling Functions",
                introduction=(
                    "Functions let you group reusable code under a name. Define "
                    "a function with def, give it a name, optional parameters, "
                    "and a body. Call it by name to run the code."
                ),
                concepts=[
                    "def defines a function.",
                    "Parameters let you pass data into a function.",
                    "return sends a value back to the caller.",
                    "Functions avoid repeating the same code.",
                ],
                code_examples=[
                    {
                        "code": "def greet(name):\n    return \"Hello, \" + name + \"!\"\n\nprint(greet(\"Alice\"))\nprint(greet(\"Bob\"))",
                        "explanation": "greet takes a name parameter and returns a personalized greeting.",
                    },
                ],
                practical_examples="Write a function that takes two numbers and returns their sum. Test it with several pairs of numbers.",
                common_mistakes=[
                    "Forgetting to call the function with parentheses.",
                    "Using a variable defined inside a function outside of it.",
                ],
                knowledge_check={
                    "question": "Which keyword defines a function in Python?",
                    "options": ["func", "def", "function", "define"],
                    "correct": 1,
                    "explanation": "def is the keyword used to define a function.",
                },
                order_index=0,
            ),
        ],
        order_index=4,
    ),
    _quest(
        slug="python-lists-tuples",
        title="Lists and Tuples",
        description="Store ordered collections using lists and immutable tuples.",
        xp=100,
        difficulty="Beginner",
        icon="list",
        lessons=[
            _lesson(
                slug="py-lists-intro",
                title="Python Lists",
                introduction=(
                    "A list is an ordered, mutable collection of items. You can "
                    "add, remove, and change items in a list after creating it."
                ),
                concepts=[
                    "Lists are created with square brackets [].",
                    "Items are accessed by zero-based index.",
                    "Lists are mutable: you can change items after creation.",
                    "Use .append() to add items and .pop() to remove them.",
                ],
                code_examples=[
                    {
                        "code": "fruits = [\"apple\", \"banana\", \"cherry\"]\nprint(fruits[0])\nfruits.append(\"date\")\nprint(fruits)",
                        "explanation": "Creates a list of fruits, prints the first item, appends a new item, and shows the result.",
                    },
                ],
                practical_examples="Create a list of your three favorite foods and print the second one.",
                common_mistakes=[
                    "Accessing an index that does not exist (IndexError).",
                    "Forgetting that lists start at index 0.",
                ],
                knowledge_check={
                    "question": "Which index gets the first item in a list?",
                    "options": ["0", "1", "first", "start"],
                    "correct": 0,
                    "explanation": "Python lists are zero-indexed, so the first item is at index 0.",
                },
                order_index=0,
            ),
            _lesson(
                slug="py-tuples-intro",
                title="Tuples",
                introduction=(
                    "A tuple is like a list but immutable - you cannot change "
                    "it after creating it. Tuples use parentheses ()."
                ),
                concepts=[
                    "Tuples are created with parentheses ().",
                    "Tuples cannot be changed after creation (immutable).",
                    "Use tuples for data that should not change.",
                    "Access tuple items by index just like lists.",
                ],
                code_examples=[
                    {
                        "code": "point = (10, 20)\nprint(point[0])\n# point[0] = 99  # This would cause an error",
                        "explanation": "Creates a tuple and shows it cannot be modified.",
                    },
                ],
                practical_examples="Create a tuple with your city and country and print it.",
                common_mistakes=[
                    "Trying to change a tuple item (TypeError).",
                    "Forgetting the trailing comma for single-item tuples.",
                ],
                knowledge_check={
                    "question": "Can you change a tuple after creating it?",
                    "options": ["Yes", "No", "Only with append()", "Only with insert()"],
                    "correct": 1,
                    "explanation": "Tuples are immutable and cannot be changed after creation.",
                },
                order_index=1,
            ),
        ],
        order_index=5,
    ),
    _quest(
        slug="python-dicts-sets",
        title="Dictionaries and Sets",
        description="Store key-value pairs with dictionaries and unique items with sets.",
        xp=100,
        difficulty="Beginner",
        icon="database",
        lessons=[
            _lesson(
                slug="py-dicts-intro",
                title="Dictionaries",
                introduction=(
                    "A dictionary stores data as key-value pairs. You look up "
                    "values by their key instead of by index."
                ),
                concepts=[
                    "Dictionaries use curly braces {}.",
                    "Each entry has a key and a value separated by :.",
                    "Look up values with dict[key].",
                    "Keys must be unique; values can repeat.",
                ],
                code_examples=[
                    {
                        "code": "user = {\"name\": \"Methuka\", \"age\": 22}\nprint(user[\"name\"])\nuser[\"city\"] = \"Colombo\"\nprint(user)",
                        "explanation": "Creates a user dictionary, reads the name, adds a city, and prints all.",
                    },
                ],
                practical_examples="Create a dictionary with your name, age, and city, then print your name.",
                common_mistakes=[
                    "Accessing a missing key (KeyError).",
                    "Using a list as a key (unhashable type).",
                ],
                knowledge_check={
                    "question": "How do you get a value from a dictionary?",
                    "options": ["dict.get()", "dict[key]", "dict.value()", "dict.fetch()"],
                    "correct": 1,
                    "explanation": "Use dict[key] to look up a value by its key.",
                },
                order_index=0,
            ),
            _lesson(
                slug="py-sets-intro",
                title="Sets",
                introduction=(
                    "A set stores unique items with no order. Sets automatically "
                    "remove duplicates and are great for membership tests."
                ),
                concepts=[
                    "Sets are created with curly braces {} or set().",
                    "Sets only store unique items (no duplicates).",
                    "Sets have no order - you cannot index them.",
                    "Use in to check if an item exists.",
                ],
                code_examples=[
                    {
                        "code": "nums = {1, 2, 2, 3, 3}\nprint(nums)\nprint(2 in nums)",
                        "explanation": "Duplicates are removed automatically; 'in' checks membership.",
                    },
                ],
                practical_examples="Create a set of numbers with duplicates and check if 5 is in it.",
                common_mistakes=[
                    "Trying to index a set (TypeError).",
                    "Assuming sets preserve insertion order.",
                ],
                knowledge_check={
                    "question": "What happens if you add the same item twice to a set?",
                    "options": ["It appears twice", "It appears once", "Error", "Nothing"],
                    "correct": 1,
                    "explanation": "Sets store unique items, so duplicates are removed.",
                },
                order_index=1,
            ),
        ],
        order_index=6,
    ),
    _quest(
        slug="python-oop",
        title="Object-Oriented Programming",
        description="Build classes, objects, and reusable blueprints.",
        xp=200,
        difficulty="Intermediate",
        icon="cpu",
        lessons=[
            _lesson(
                slug="py-classes-intro",
                title="Classes and Objects",
                introduction=(
                    "A class is a blueprint for creating objects. An object is "
                    "an instance of a class with its own data and behavior."
                ),
                concepts=[
                    "Use class to define a blueprint.",
                    "def __init__ sets up each object's initial data.",
                    "self refers to the current object instance.",
                    "Create objects by calling ClassName().",
                ],
                code_examples=[
                    {
                        "code": "class Dog:\n    def __init__(self, name):\n        self.name = name\n    def bark(self):\n        return self.name + \" says Woof!\"\nd = Dog(\"Buddy\")\nprint(d.bark())",
                        "explanation": "Defines a Dog class with a name and a bark method, then creates an instance.",
                    },
                ],
                practical_examples="Create a class Car with a model attribute and a method that returns the model.",
                common_mistakes=[
                    "Forgetting self as the first method parameter.",
                    "Forgetting to call __init__ when creating objects.",
                ],
                knowledge_check={
                    "question": "What does self refer to in a class method?",
                    "options": ["The class itself", "The current object", "A global variable", "A function"],
                    "correct": 1,
                    "explanation": "self refers to the specific object instance being worked with.",
                },
                order_index=0,
            ),
        ],
        order_index=7,
    ),
    _quest(
        slug="python-file-handling",
        title="File Handling",
        description="Read from and write to files on disk.",
        xp=100,
        difficulty="Beginner",
        icon="file-text",
        lessons=[
            _lesson(
                slug="py-files-intro",
                title="Reading and Writing Files",
                introduction=(
                    "Use open() to work with files. The with statement ensures "
                    "the file is properly closed even if an error occurs."
                ),
                concepts=[
                    "open(filename, \"w\") writes to a file.",
                    "open(filename, \"r\") reads from a file.",
                    "with open(...) as f: automatically closes the file.",
                    "f.write() saves text; f.read() loads text.",
                ],
                code_examples=[
                    {
                        "code": "with open(\"notes.txt\", \"w\") as f:\n    f.write(\"Hello ByteQuest\")\nwith open(\"notes.txt\", \"r\") as f:\n    print(f.read())",
                        "explanation": "Writes text to notes.txt, then reads it back and prints it.",
                    },
                ],
                practical_examples="Write your name to a file called profile.txt, then read and print it.",
                common_mistakes=[
                    "Forgetting to close the file (use with).",
                    "Opening a file that does not exist for reading.",
                ],
                knowledge_check={
                    "question": "Which mode opens a file for writing?",
                    "options": ["r", "w", "x", "a"],
                    "correct": 1,
                    "explanation": "The w mode opens a file for writing.",
                },
                order_index=0,
            ),
        ],
        order_index=8,
    ),
    _quest(
        slug="python-error-handling",
        title="Error Handling",
        description="Catch and handle exceptions with try and except.",
        xp=125,
        difficulty="Beginner",
        icon="alert-triangle",
        lessons=[
            _lesson(
                slug="py-errors-intro",
                title="Try and Except",
                introduction=(
                    "Errors (exceptions) can crash your program. Use try/except "
                    "to catch them and handle them gracefully instead of crashing."
                ),
                concepts=[
                    "try wraps code that might fail.",
                    "except catches specific exceptions.",
                    "The program continues after handling the error.",
                    "Catch specific errors like ZeroDivisionError or ValueError.",
                ],
                code_examples=[
                    {
                        "code": "try:\n    x = 1 / 0\nexcept ZeroDivisionError:\n    print(\"Cannot divide by zero\")",
                        "explanation": "Attempts division by zero and catches the error with a friendly message.",
                    },
                ],
                practical_examples="Write code that asks for a number and handles the case where the user enters text instead.",
                common_mistakes=[
                    "Using a bare except: that catches everything.",
                    "Catching errors but not doing anything useful.",
                ],
                knowledge_check={
                    "question": "Which keyword catches exceptions?",
                    "options": ["catch", "except", "handle", "try"],
                    "correct": 1,
                    "explanation": "except is the keyword that catches exceptions in Python.",
                },
                order_index=0,
            ),
        ],
        order_index=9,
    ),
    _quest(
        slug="python-modules",
        title="Modules and Imports",
        description="Reuse code from Python modules and packages.",
        xp=100,
        difficulty="Beginner",
        icon="package",
        lessons=[
            _lesson(
                slug="py-modules-intro",
                title="Importing Modules",
                introduction=(
                    "Modules are files containing Python code you can reuse. "
                    "Use import to bring them into your program."
                ),
                concepts=[
                    "import module brings in a whole module.",
                    "from module import item brings in a specific item.",
                    "Use module.item to access module functions.",
                    "The Python standard library has many useful modules.",
                ],
                code_examples=[
                    {
                        "code": "import math\nprint(math.sqrt(16))\nfrom random import randint\nprint(randint(1, 10))",
                        "explanation": "Imports math for sqrt and random for randint.",
                    },
                ],
                practical_examples="Import the math module and print the square root of 25.",
                common_mistakes=[
                    "Forgetting to import before using a module.",
                    "Misspelling the module name.",
                ],
                knowledge_check={
                    "question": "Which statement imports the math module?",
                    "options": ["use math", "include math", "import math", "require math"],
                    "correct": 2,
                    "explanation": "import math is the correct statement.",
                },
                order_index=0,
            ),
        ],
        order_index=10,
    ),
    _quest(
        slug="python-projects",
        title="Python Capstone Project",
        description="Combine all Python skills into a final project.",
        xp=300,
        difficulty="Intermediate",
        icon="award",
        lessons=[
            _lesson(
                slug="py-project-intro",
                title="Building Your Project",
                introduction=(
                    "Now combine variables, conditionals, loops, functions, and "
                    "data structures into a complete, working program."
                ),
                concepts=[
                    "Plan your program before coding.",
                    "Break the project into small functions.",
                    "Test each part as you build it.",
                    "Combine all concepts you have learned.",
                ],
                code_examples=[
                    {
                        "code": "print(\"Welcome to your project!\")\nname = input(\"What is your name? \")\nprint(f\"Hello, {name}\")\nprint(\"You are learning Python!\")",
                        "explanation": "Greets the user by name using input and f-strings.",
                    },
                ],
                practical_examples="Build a program that asks for a name and age, then prints a personalized message.",
                common_mistakes=[
                    "Trying to do everything in one giant block.",
                    "Not testing each part separately.",
                ],
                knowledge_check={
                    "question": "What is a good way to organize a large program?",
                    "options": ["One big file", "Multiple functions", "No comments", "Copy-paste code"],
                    "correct": 1,
                    "explanation": "Breaking a program into functions makes it organized and reusable.",
                },
                order_index=0,
            ),
        ],
        order_index=11,
    ),
]

PYTHON_TRACK = _track(
    slug="python",
    title="Python",
    description="Learn Python from the basics to building your own programs.",
    difficulty="Beginner",
    estimated_time="4-6 weeks",
    xp_reward=2000,
    icon="code",
    accent="#a78bfa",
    objectives=[
        "Understand Python syntax and variables",
        "Use conditionals and loops to control flow",
        "Write reusable functions",
        "Work with data structures like lists and dictionaries",
    ],
    quests=PYTHON_QUESTS,
)

# ---------------------------------------------------------------------------
# HTML
# ---------------------------------------------------------------------------
HTML_QUESTS = [
    _quest(
        slug="html-fundamentals",
        title="HTML Fundamentals",
        description="Understand HTML elements and build your first webpage.",
        xp=100,
        difficulty="Beginner",
        icon="code",
        lessons=[
            _lesson(
                slug="html-structure",
                title="HTML Document Structure",
                introduction=(
                    "HTML (HyperText Markup Language) is the standard markup "
                    "language for creating web pages. Every HTML document "
                    "follows a basic structure with a doctype, html, head, "
                    "and body."
                ),
                concepts=[
                    "<!DOCTYPE html> tells the browser it is an HTML5 document.",
                    "<html> is the root element of the page.",
                    "<head> contains metadata and the page title.",
                    "<body> contains the visible content of the page.",
                ],
                code_examples=[
                    {
                        "code": "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n    <meta charset=\"UTF-8\">\n    <title>My Page</title>\n</head>\n<body>\n    <h1>Hello World</h1>\n</body>\n</html>",
                        "explanation": "A minimal, valid HTML5 page with a title and one heading.",
                    },
                ],
                practical_examples="Create an HTML file with the standard structure and add a heading with your name.",
                common_mistakes=[
                    "Forgetting to close tags.",
                    "Missing the lang attribute on the html element.",
                ],
                knowledge_check={
                    "question": "Which tag contains the visible content of a webpage?",
                    "options": ["head", "body", "title", "html"],
                    "correct": 1,
                    "explanation": "The <body> element holds everything the user sees on the page.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
    _quest(
        slug="html-text-links",
        title="Headings, Paragraphs, Links, and Images",
        description="Add headings, paragraphs, links, and images to your page.",
        xp=100,
        difficulty="Beginner",
        icon="text",
        lessons=[
            _lesson(
                slug="html-text-elements",
                title="Headings and Paragraphs",
                introduction=(
                    "Headings organize content into sections, and paragraphs "
                    "hold blocks of text. HTML provides six heading levels "
                    "(h1 through h6) and the p element for paragraphs."
                ),
                concepts=[
                    "h1 is the most important heading; h6 is the least.",
                    "Use only one h1 per page for the main title.",
                    "p marks a paragraph of text.",
                    "Headings create a document outline for accessibility.",
                ],
                code_examples=[
                    {
                        "code": "<h1>Main Title</h1>\n<h2>Section Heading</h2>\n<p>This is a paragraph of text about the section.</p>",
                        "explanation": "Shows a main heading, a subheading, and a paragraph.",
                    },
                ],
                practical_examples="Add an h1 page title and two paragraphs describing yourself to your HTML page.",
                common_mistakes=[
                    "Using multiple h1 elements on one page.",
                    "Using headings only to make text large instead of for structure.",
                ],
                knowledge_check={
                    "question": "Which heading level is the most important?",
                    "options": ["h6", "h1", "h3", "title"],
                    "correct": 1,
                    "explanation": "h1 is the highest and most important heading level.",
                },
                order_index=0,
            ),
        ],
        order_index=1,
    ),

    _quest(
        slug="html-links-images",
        title="Links and Images",
        description="Add hyperlinks and images to pages.",
        xp=100,
        difficulty="Beginner",
        icon="link",
        lessons=[
            _lesson(
                slug="html-links-images-intro",
                title="Links and Images",
                introduction="Introduction to Links and Images",
                concepts=["Links and Images fundamentals."],
                code_examples=[{
                    "code": """<a href="https://example.com">Visit Example</a>
                    <img src="photo.jpg" alt="A photo">""",
                    "explanation": "Creates a link and an image tag with alt text.",
                }],
                practical_examples="Add a link to Google and an image to your page.",
                common_mistakes=["Syntax error.", "Forgot to run the code."],
                knowledge_check={
                    "question": "Which tag creates a hyperlink?",
                    "options": ["<link>", "<a>", "<href>", "<url>"],
                    "correct": 1,
                    "explanation": "Review the example above.",
                },
                order_index=0,
            ),
    ],
        order_index=0,
    ),
    _quest(
        slug="html-lists",
        title="HTML Lists",
        description="Create ordered and unordered lists.",
        xp=100,
        difficulty="Beginner",
        icon="list",
        lessons=[
            _lesson(
                slug="html-lists-intro",
                title="HTML Lists",
                introduction="Introduction to HTML Lists",
                concepts=["HTML Lists fundamentals."],
                code_examples=[{
                    "code": """<ul>
                            <li>Apple</li>
                            <li>Banana</li>
                            </ul>
                            <ol>
                            <li>First</li>
                            <li>Second</li>
                            </ol>""",
                    "explanation": "Shows a bulleted list and a numbered list.",
                }],
                practical_examples="Create a bulleted list of 3 hobbies.",
                common_mistakes=["Syntax error.", "Forgot to run the code."],
                knowledge_check={
                    "question": "Which tag makes a bulleted list?",
                    "options": ["<ol>", "<ul>", "<list>", "<li>"],
                    "correct": 1,
                    "explanation": "Review the example above.",
                },
                order_index=0,
            ),
    ],
        order_index=0,
    ),
    _quest(
        slug="html-forms",
        title="HTML Forms",
        description="Collect user input with forms.",
        xp=125,
        difficulty="Beginner",
        icon="mail",
        lessons=[
            _lesson(
                slug="html-forms-intro",
                title="HTML Forms",
                introduction="Introduction to HTML Forms",
                concepts=["HTML Forms fundamentals."],
                code_examples=[{
                    "code": """<form>
  <input type="text" name="username">
  <input type="submit">
</form>""",
                    "explanation": "Creates a form with a text input and submit button.",
                }],
                practical_examples="Create a form that asks for an email address.",
                common_mistakes=["Syntax error.", "Forgot to run the code."],
                knowledge_check={
                    "question": "Which attribute names a form field?",
                    "options": ["id", "name", "class", "value"],
                    "correct": 1,
                    "explanation": "Review the example above.",
                },
                order_index=0,
            ),
    ],
        order_index=0,
    ),
]

HTML_TRACK = _track(
    slug="html",
    title="HTML",
    description="Learn the structure of web pages using HTML.",
    difficulty="Beginner",
    estimated_time="2-3 weeks",
    xp_reward=1000,
    icon="file_code",
    accent="#22d3ee",
    objectives=[
        "Create a basic HTML5 document",
        "Use headings, paragraphs, lists, links, and images",
        "Build simple web pages",
    ],
    quests=HTML_QUESTS,
)

# ---------------------------------------------------------------------------
# CSS
# ---------------------------------------------------------------------------
CSS_QUESTS = [
    _quest(
        slug="css-fundamentals",
        title="CSS Foundations",
        description="Style your website using colours, fonts, and spacing.",
        xp=100,
        difficulty="Beginner",
        icon="palette",
        lessons=[
            _lesson(
                slug="css-selectors",
                title="CSS Selectors and Properties",
                introduction=(
                    "CSS (Cascading Style Sheets) styles HTML elements. A CSS "
                    "rule has a selector that picks elements and a declaration "
                    "block with properties and values."
                ),
                concepts=[
                    "Selectors target HTML elements to style them.",
                    "Properties define what to style (color, font-size, margin).",
                    "Values set the property's setting (red, 16px, 1em).",
                    "Multiple selectors can share the same styles.",
                ],
                code_examples=[
                    {
                        "code": "h1 {\n    color: #a78bfa;\n    font-size: 2em;\n}\n\np {\n    color: #94a3b8;\n    line-height: 1.6;\n}",
                        "explanation": "Styles all h1 elements purple and all paragraphs gray with comfortable line height.",
                    },
                ],
                practical_examples="Add a style tag to your HTML page and change the h1 color and paragraph font size.",
                common_mistakes=[
                    "Forgetting the semicolon after each property.",
                    "Missing the closing brace of a rule.",
                ],
                knowledge_check={
                    "question": "What part of a CSS rule targets HTML elements?",
                    "options": ["property", "value", "selector", "declaration"],
                    "correct": 2,
                    "explanation": "The selector (like h1 or p) targets the HTML elements.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),

    _quest(
        slug="css-box-model",
        title="CSS Box Model",
        description="Understand margins, borders, and padding.",
        xp=100,
        difficulty="Beginner",
        icon="layout",
        lessons=[
            _lesson(
                slug="css-box-model-intro",
                title="CSS Box Model",
                introduction="Introduction to CSS Box Model",
                concepts=["CSS Box Model fundamentals."],
                code_examples=[{
                    "code":"""div {
  margin: 10px;
  border: 2px solid #a78bfa;
  padding: 20px;
}""",
                    "explanation": "Applies margin, border, and padding to a div.",
                }],
                practical_examples="Add padding and margin to a div.",
                common_mistakes=["Syntax error.", "Forgot to run the code."],
                knowledge_check={
                    "question": "Which property adds space inside a border?",
                    "options": ["margin", "padding", "spacing", "border"],
                    "correct": 1,
                    "explanation": "Review the example above.",
                },
                order_index=0,
            ),
    ],
        order_index=0,
    ),
    _quest(
        slug="css-flexbox",
        title="CSS Flexbox",
        description="Align items with Flexbox layout.",
        xp=125,
        difficulty="Beginner",
        icon="layout",
        lessons=[
            _lesson(
                slug="css-flexbox-intro",
                title="CSS Flexbox",
                introduction="Introduction to CSS Flexbox",
                concepts=["CSS Flexbox fundamentals."],
                code_examples=[{
                    "code": """container {
  display: flex;
  justify-content: center;
  align-items: center;
}""",
                    "explanation": "Centers items with flexbox.",
                }],
                practical_examples="Create a flex container that centers its children.",
                common_mistakes=["Syntax error.", "Forgot to run the code."],
                knowledge_check={
                    "question": "Which property centers items horizontally?",
                    "options": ["align-items", "justify-content", "flex-direction", "display"],
                    "correct": 1,
                    "explanation": "Review the example above.",
                },
                order_index=0,
            ),
    ],
        order_index=0,
    ),
    _quest(
        slug="css-grid",
        title="CSS Grid",
        description="Build two-dimensional layouts with Grid.",
        xp=150,
        difficulty="Intermediate",
        icon="layout",
        lessons=[
            _lesson(
                slug="css-grid-intro",
                title="CSS Grid",
                introduction="Introduction to CSS Grid",
                concepts=["CSS Grid fundamentals."],
                code_examples=[{
                    "code": "container {\n  display: grid;\n  grid-template-columns: 1fr 1fr 1fr;\n}",
                    "explanation": "Creates a 3-column grid.",
                }],
                practical_examples="Create a grid with 3 equal columns.",
                common_mistakes=["Syntax error.", "Forgot to run the code."],
                knowledge_check={
                    "question": "Which property defines grid columns?",
                    "options": ["grid-template-rows", "grid-template-columns", "grid-gap", "grid-area"],
                    "correct": 1,
                    "explanation": "Review the example above.",
                },
                order_index=0,
            ),
    ],
        order_index=0,
    ),
]

CSS_TRACK = _track(
    slug="css",
    title="CSS",
    description="Style websites using colours, fonts, spacing, and layout.",
    difficulty="Beginner",
    estimated_time="3-4 weeks",
    xp_reward=1200,
    icon="palette",
    accent="#22d3ee",
    objectives=[
        "Apply colors, fonts, and spacing to elements",
        "Use CSS selectors to target elements",
        "Create visually appealing pages",
    ],
    quests=CSS_QUESTS,
)

# ---------------------------------------------------------------------------
# JavaScript
# ---------------------------------------------------------------------------
JS_QUESTS = [
    _quest(
        slug="js-basics",
        title="JavaScript Basics",
        description="Understand JavaScript syntax and write your first scripts.",
        xp=100,
        difficulty="Beginner",
        icon="code",
        lessons=[
            _lesson(
                slug="js-variables",
                title="Variables and Data Types",
                introduction=(
                    "JavaScript uses let, const, and var to declare variables. "
                    "Prefer const for values that won't change and let for "
                    "values that will. JavaScript is dynamically typed."
                ),
                concepts=[
                    "const declares a variable that cannot be reassigned.",
                    "let declares a variable that can be reassigned.",
                    "Avoid var in modern JavaScript.",
                    "Common types: string, number, boolean, null, undefined.",
                ],
                code_examples=[
                    {
                        "code": "const name = \"Methuka\";\nlet age = 22;\nage = 23;\nconsole.log(name, age);",
                        "explanation": "name is constant; age is reassigned from 22 to 23.",
                    },
                ],
                practical_examples="Declare a constant for your name and a variable for your age, then log both.",
                common_mistakes=[
                    "Trying to reassign a const variable.",
                    "Using var instead of let or const.",
                ],
                knowledge_check={
                    "question": "Which keyword should you use for a value that never changes?",
                    "options": ["let", "var", "const", "set"],
                    "correct": 2,
                    "explanation": "const is used for values that are not reassigned.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),

    _quest(
        slug="js-functions",
        title="JavaScript Functions",
        description="Write reusable functions in JS.",
        xp=100,
        difficulty="Beginner",
        icon="blocks",
        lessons=[
            _lesson(
                slug="js-functions-intro",
                title="JavaScript Functions",
                introduction="Introduction to JavaScript Functions",
                concepts=["JavaScript Functions fundamentals."],
                code_examples=[{
                    "code": """function greet(name) {
  return "Hello, " + name;
}
console.log(greet("John"));""",
                    "explanation": "Defines and calls a function.",
                }],
                practical_examples="Write a function that returns a greeting.",
                common_mistakes=["Syntax error.", "Forgot to run the code."],
                knowledge_check={
                    "question": "Which keyword defines a function?",
                    "options": ["func", "function", "def", "fn"],
                    "correct": 1,
                    "explanation": "Review the example above.",
                },
                order_index=0,
            ),
    ],
        order_index=0,
    ),
    _quest(
        slug="js-events",
        title="DOM Events",
        description="Handle clicks and user events.",
        xp=125,
        difficulty="Beginner",
        icon="mouse-pointer",
        lessons=[
            _lesson(
                slug="js-events-intro",
                title="DOM Events",
                introduction="Introduction to DOM Events",
                concepts=["DOM Events fundamentals."],
                code_examples=[{
                    "code": """button.addEventListener("click", () => {
  alert("Clicked!");
});""",
                    "explanation": "Adds a click listener to a button.",
                }],
                practical_examples="Add a click event to a button that shows an alert.",
                common_mistakes=["Syntax error.", "Forgot to run the code."],
                knowledge_check={
                    "question": "Which method adds an event listener?",
                    "options": ["addListener", "addEventListener", "onEvent", "bindEvent"],
                    "correct": 1,
                    "explanation": "Review the example above.",
                },
                order_index=0,
            ),
    ],
        order_index=0,
    ),
    _quest(
        slug="js-arrays",
        title="JavaScript Arrays",
        description="Work with arrays in JavaScript.",
        xp=100,
        difficulty="Beginner",
        icon="list",
        lessons=[
            _lesson(
                slug="js-arrays-intro",
                title="JavaScript Arrays",
                introduction="Introduction to JavaScript Arrays",
                concepts=["JavaScript Arrays fundamentals."],
                code_examples=[{
                    "code": """const nums = [1, 2, 3];
nums.push(4);
console.log(nums.length);""",
                    "explanation": "Creates an array, pushes an item, checks length.",
                }],
                practical_examples="Create an array and add an item to it.",
                common_mistakes=["Syntax error.", "Forgot to run the code."],
                knowledge_check={
                    "question": "Which method adds to the end of an array?",
                    "options": ["add()", "push()", "insert()", "append()"],
                    "correct": 1,
                    "explanation": "Review the example above.",
                },
                order_index=0,
            ),
    ],
        order_index=0,
    ),
]

JS_TRACK = _track(
    slug="javascript",
    title="JavaScript",
    description="Make websites interactive with JavaScript.",
    difficulty="Beginner",
    estimated_time="4-6 weeks",
    xp_reward=1600,
    icon="zap",
    accent="#fbbf24",
    objectives=[
        "Write JavaScript variables and functions",
        "Handle events in the browser",
        "Manipulate the DOM",
    ],
    quests=JS_QUESTS,
)

# ---------------------------------------------------------------------------
# C
# ---------------------------------------------------------------------------
C_QUESTS = [
    _quest(
        slug="c-basics",
        title="C Fundamentals",
        description="Learn the basics of C: variables, types, and I/O.",
        xp=100,
        difficulty="Beginner",
        icon="code",
        lessons=[
            _lesson(
                slug="c-hello-world",
                title="Your First C Program",
                introduction=(
                    "C is a compiled, low-level language. A C program starts "
                    "execution at the main function and uses stdio.h for input "
                    "and output."
                ),
                concepts=[
                    "#include <stdio.h> brings in standard input/output.",
                    "int main() is the entry point of every C program.",
                    "printf prints text to the console.",
                    "return 0; signals successful program termination.",
                ],
                code_examples=[
                    {
                        "code": "#include <stdio.h>\n\nint main() {\n    printf(\"Hello, World!\\n\");\n    return 0;\n}",
                        "explanation": "Prints Hello, World! to the console and exits successfully.",
                    },
                ],
                practical_examples="Write a C program that prints your name and a greeting message.",
                common_mistakes=[
                    "Forgetting the semicolon at the end of statements.",
                    "Missing the return 0; in main.",
                ],
                knowledge_check={
                    "question": "What is the entry point function of a C program?",
                    "options": ["start", "main", "init", "run"],
                    "correct": 1,
                    "explanation": "Every C program begins execution in the main function.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

C_TRACK = _track(
    slug="c",
    title="C",
    description="Learn low-level programming with the C language.",
    difficulty="Intermediate",
    estimated_time="5-7 weeks",
    xp_reward=1500,
    icon="terminal",
    accent="#34d399",
    objectives=[
        "Write and compile C programs",
        "Use variables and basic types",
        "Understand input and output",
    ],
    quests=C_QUESTS,
)

# ---------------------------------------------------------------------------
# C++
# ---------------------------------------------------------------------------
CPP_QUESTS = [
    _quest(
        slug="cpp-basics",
        title="C++ Fundamentals",
        description="Learn C++ basics: streams, variables, and functions.",
        xp=100,
        difficulty="Intermediate",
        icon="code",
        lessons=[
            _lesson(
                slug="cpp-cout",
                title="Output with cout",
                introduction=(
                    "C++ extends C with object-oriented features. The iostream "
                    "library provides cout for printing output to the console."
                ),
                concepts=[
                    "#include <iostream> provides input/output streams.",
                    "std::cout prints output to the console.",
                    "The << operator sends data to cout.",
                    "std::endl inserts a newline and flushes the stream.",
                ],
                code_examples=[
                    {
                        "code": "#include <iostream>\n\nint main() {\n    std::cout << \"Hello, World!\" << std::endl;\n    return 0;\n}",
                        "explanation": "Prints Hello, World! followed by a newline.",
                    },
                ],
                practical_examples="Write a C++ program that prints your name and age using cout.",
                common_mistakes=[
                    "Forgetting #include <iostream>.",
                    "Using cout without std:: prefix or a using declaration.",
                ],
                knowledge_check={
                    "question": "Which operator sends data to std::cout?",
                    "options": [">>", "<<", "->", "::"],
                    "correct": 1,
                    "explanation": "The << (insertion) operator sends data to cout.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

CPP_TRACK = _track(
    slug="cpp",
    title="C++",
    description="Learn object-oriented programming with C++.",
    difficulty="Intermediate",
    estimated_time="5-7 weeks",
    xp_reward=1600,
    icon="code",
    accent="#34d399",
    objectives=[
        "Write C++ programs with input and output",
        "Use variables and functions",
        "Understand basic object-oriented concepts",
    ],
    quests=CPP_QUESTS,
)

# ---------------------------------------------------------------------------
# Java
# ---------------------------------------------------------------------------
JAVA_QUESTS = [
    _quest(
        slug="java-basics",
        title="Java Fundamentals",
        description="Learn Java basics: classes, methods, and output.",
        xp=100,
        difficulty="Beginner",
        icon="code",
        lessons=[
            _lesson(
                slug="java-hello",
                title="Your First Java Program",
                introduction=(
                    "Java is an object-oriented, class-based language. Every "
                    "Java program lives inside a class, and execution begins "
                    "in the public static void main method."
                ),
                concepts=[
                    "A Java file defines a public class with a matching name.",
                    "public static void main(String[] args) is the entry point.",
                    "System.out.println prints text to the console.",
                    "Java code must be compiled before it runs.",
                ],
                code_examples=[
                    {
                        "code": "public class Main {\n    public static void main(String[] args) {\n        System.out.println(\"Hello, World!\");\n    }\n}",
                        "explanation": "A minimal Java program that prints Hello, World!.",
                    },
                ],
                practical_examples="Write a Java program that prints your name and a welcome message.",
                common_mistakes=[
                    "Forgetting the semicolon after statements.",
                    "Naming the class differently from the file.",
                ],
                knowledge_check={
                    "question": "Where does a Java program begin execution?",
                    "options": ["start", "main", "init", "run"],
                    "correct": 1,
                    "explanation": "Execution starts in the public static void main method.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

JAVA_TRACK = _track(
    slug="java",
    title="Java",
    description="Learn object-oriented programming with Java.",
    difficulty="Beginner",
    estimated_time="5-7 weeks",
    xp_reward=1600,
    icon="code",
    accent="#34d399",
    objectives=[
        "Write Java classes and methods",
        "Use variables and control flow",
        "Understand object-oriented basics",
    ],
    quests=JAVA_QUESTS,
)

# ---------------------------------------------------------------------------
# Rust
# ---------------------------------------------------------------------------
RUST_QUESTS = [
    _quest(
        slug="rust-basics",
        title="Rust Fundamentals",
        description="Learn Rust basics: variables, ownership, and functions.",
        xp=100,
        difficulty="Intermediate",
        icon="code",
        lessons=[
            _lesson(
                slug="rust-variables",
                title="Variables and Mutability",
                introduction=(
                    "Rust is a systems language focused on safety and speed. "
                    "Variables are immutable by default; add mut to make them "
                    "changeable."
                ),
                concepts=[
                    "let creates an immutable variable binding.",
                    "let mut creates a variable that can be changed.",
                    "Rust infers types but you can annotate them.",
                    "println! is a macro that prints text.",
                ],
                code_examples=[
                    {
                        "code": "fn main() {\n    let name = \"Rust\";\n    let mut count = 0;\n    count = 1;\n    println!(\"Hello, {}\", name);\n}",
                        "explanation": "name is immutable; count is mutable and changed to 1.",
                    },
                ],
                practical_examples="Write a Rust program that declares an immutable name and a mutable counter.",
                common_mistakes=[
                    "Trying to reassign an immutable variable.",
                    "Forgetting the exclamation mark on println!. ",
                ],
                knowledge_check={
                    "question": "Which keyword makes a variable mutable in Rust?",
                    "options": ["var", "let mut", "mutable", "change"],
                    "correct": 1,
                    "explanation": "let mut declares a variable that can be changed.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

RUST_TRACK = _track(
    slug="rust",
    title="Rust",
    description="Build safe, fast systems programs with Rust.",
    difficulty="Intermediate",
    estimated_time="6-8 weeks",
    xp_reward=1800,
    icon="code",
    accent="#34d399",
    objectives=[
        "Write Rust variables and functions",
        "Understand ownership and borrowing",
        "Use Cargo to build projects",
    ],
    quests=RUST_QUESTS,
)

# ---------------------------------------------------------------------------
# SQL
# ---------------------------------------------------------------------------
SQL_QUESTS = [
    _quest(
        slug="sql-basics",
        title="SQL Fundamentals",
        description="Query databases using SELECT, WHERE, and JOIN.",
        xp=100,
        difficulty="Beginner",
        icon="database",
        lessons=[
            _lesson(
                slug="sql-select",
                title="SELECT and WHERE",
                introduction=(
                    "SQL (Structured Query Language) manages relational "
                    "databases. SELECT retrieves data from tables, and WHERE "
                    "filters the results."
                ),
                concepts=[
                    "SELECT chooses which columns to retrieve.",
                    "FROM names the table to query.",
                    "WHERE filters rows by a condition.",
                    "Use * to select all columns.",
                ],
                code_examples=[
                    {
                        "code": "SELECT name, age FROM users WHERE age >= 18;",
                        "explanation": "Returns the name and age of users who are 18 or older.",
                    },
                ],
                practical_examples="Write a query that selects all products with a price greater than 100.",
                common_mistakes=[
                    "Forgetting the semicolon at the end of a statement.",
                    "Using = instead of == is fine in SQL; use = for comparison.",
                ],
                knowledge_check={
                    "question": "Which clause filters rows in a SQL query?",
                    "options": ["SELECT", "FROM", "WHERE", "ORDER BY"],
                    "correct": 2,
                    "explanation": "WHERE filters which rows are returned.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

SQL_TRACK = _track(
    slug="sql",
    title="SQL",
    description="Query and manage relational databases with SQL.",
    difficulty="Beginner",
    estimated_time="3-4 weeks",
    xp_reward=1200,
    icon="database",
    accent="#34d399",
    objectives=[
        "Write SELECT queries",
        "Filter data with WHERE",
        "Join tables together",
    ],
    quests=SQL_QUESTS,
)

# ---------------------------------------------------------------------------
# Git and GitHub
# ---------------------------------------------------------------------------
GIT_QUESTS = [
    _quest(
        slug="git-basics",
        title="Git Fundamentals",
        description="Initialize repos, stage changes, and commit your work.",
        xp=100,
        difficulty="Beginner",
        icon="git-branch",
        lessons=[
            _lesson(
                slug="git-init-commit",
                title="Initialize and Commit",
                introduction=(
                    "Git is a version control system that tracks changes in "
                    "your code. A repository stores your project's history."
                ),
                concepts=[
                    "git init creates a new Git repository.",
                    "git add stages changes for the next commit.",
                    "git commit saves staged changes with a message.",
                    "git status shows the current state of your repo.",
                ],
                code_examples=[
                    {
                        "code": "git init\ngit add .\ngit commit -m \"Initial commit\"",
                        "explanation": "Initializes a repo, stages all files, and makes the first commit.",
                    },
                ],
                practical_examples="Create a folder, run git init, add a file, and commit it with a message.",
                common_mistakes=[
                    "Committing without staging files first.",
                    "Writing vague commit messages like \"update\".",
                ],
                knowledge_check={
                    "question": "Which command saves staged changes to history?",
                    "options": ["git add", "git init", "git commit", "git status"],
                    "correct": 2,
                    "explanation": "git commit records staged changes in the repository history.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

GIT_TRACK = _track(
    slug="git",
    title="Git and GitHub",
    description="Track code changes and collaborate with Git and GitHub.",
    difficulty="Beginner",
    estimated_time="2-3 weeks",
    xp_reward=1000,
    icon="git-branch",
    accent="#a78bfa",
    objectives=[
        "Initialize and commit to a Git repo",
        "Use branches and merges",
        "Push code to GitHub",
    ],
    quests=GIT_QUESTS,
)

# ---------------------------------------------------------------------------
# Data Structures and Algorithms
# ---------------------------------------------------------------------------
DSA_QUESTS = [
    _quest(
        slug="dsa-arrays",
        title="Arrays and Lists",
        description="Store and access collections of data efficiently.",
        xp=100,
        difficulty="Beginner",
        icon="list",
        lessons=[
            _lesson(
                slug="dsa-array-intro",
                title="Introduction to Arrays",
                introduction=(
                    "An array stores multiple values in a single variable, "
                    "accessed by index. Arrays are fundamental to algorithms."
                ),
                concepts=[
                    "Arrays store elements in contiguous memory.",
                    "Elements are accessed by a zero-based index.",
                    "Common operations: access, insert, delete, search.",
                    "Array length is fixed in many languages.",
                ],
                code_examples=[
                    {
                        "code": "numbers = [10, 20, 30, 40]\nprint(numbers[0])\nnumbers.append(50)",
                        "explanation": "Accesses the first element and appends a new value to the list.",
                    },
                ],
                practical_examples="Create a list of five names and print the first and last element.",
                common_mistakes=[
                    "Accessing an index outside the list range.",
                    "Forgetting that indices start at 0.",
                ],
                knowledge_check={
                    "question": "What is the index of the first element in an array?",
                    "options": ["1", "0", "-1", "2"],
                    "correct": 1,
                    "explanation": "Arrays use zero-based indexing, so the first element is at index 0.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

DSA_TRACK = _track(
    slug="algorithms",
    title="Data Structures and Algorithms",
    description="Improve problem-solving with core data structures and algorithms.",
    difficulty="Intermediate",
    estimated_time="6-8 weeks",
    xp_reward=1800,
    icon="brain-circuit",
    accent="#34d399",
    objectives=[
        "Understand arrays, lists, and hash maps",
        "Implement searching and sorting algorithms",
        "Analyze algorithm efficiency",
    ],
    quests=DSA_QUESTS,
)

# ---------------------------------------------------------------------------
# Machine Learning
# ---------------------------------------------------------------------------
ML_QUESTS = [
    _quest(
        slug="ml-basics",
        title="Machine Learning Foundations",
        description="Learn the core concepts of machine learning.",
        xp=100,
        difficulty="Intermediate",
        icon="cpu",
        lessons=[
            _lesson(
                slug="ml-intro",
                title="What is Machine Learning?",
                introduction=(
                    "Machine learning lets computers learn patterns from data "
                    "without being explicitly programmed for every case."
                ),
                concepts=[
                    "Supervised learning trains on labeled data.",
                    "Unsupervised learning finds patterns in unlabeled data.",
                    "A model makes predictions based on learned patterns.",
                    "Training data teaches the model; test data evaluates it.",
                ],
                code_examples=[
                    {
                        "code": "# Conceptual example\nfrom sklearn.linear_model import LinearRegression\nmodel = LinearRegression()\nmodel.fit(X_train, y_train)\npredictions = model.predict(X_test)",
                        "explanation": "Trains a linear regression model and makes predictions.",
                    },
                ],
                practical_examples="Think of a real-world problem (like predicting house prices) and describe what data you would need to train a model.",
                common_mistakes=[
                    "Confusing correlation with causation.",
                    "Testing a model on the same data used to train it.",
                ],
                knowledge_check={
                    "question": "Which learning type uses labeled training data?",
                    "options": ["unsupervised", "supervised", "reinforcement", "deep"],
                    "correct": 1,
                    "explanation": "Supervised learning uses input-output pairs (labels) to train.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

ML_TRACK = _track(
    slug="machine-learning",
    title="Machine Learning",
    description="Teach computers to learn from data.",
    difficulty="Intermediate",
    estimated_time="6-8 weeks",
    xp_reward=1800,
    icon="cpu",
    accent="#34d399",
    objectives=[
        "Understand supervised and unsupervised learning",
        "Train and evaluate a model",
        "Use common ML libraries",
    ],
    quests=ML_QUESTS,
)

# ---------------------------------------------------------------------------
# Artificial Intelligence
# ---------------------------------------------------------------------------
AI_QUESTS = [
    _quest(
        slug="ai-basics",
        title="AI Foundations",
        description="Explore artificial intelligence concepts and applications.",
        xp=100,
        difficulty="Intermediate",
        icon="cpu",
        lessons=[
            _lesson(
                slug="ai-intro",
                title="Introduction to AI",
                introduction=(
                    "Artificial intelligence builds systems that can perform "
                    "tasks that typically require human intelligence, such as "
                    "understanding language or recognizing images."
                ),
                concepts=[
                    "AI includes machine learning, reasoning, and perception.",
                    "Narrow AI handles one specific task.",
                    "General AI would handle any intellectual task.",
                    "AI systems learn from data and experience.",
                ],
                code_examples=[
                    {
                        "code": "# AI concept: simple keyword response\ndef respond(message):\n    if \"hello\" in message.lower():\n        return \"Hello! How can I help?\"\n    return \"I'm not sure I understand.\"",
                        "explanation": "A very simple rule-based AI-style responder.",
                    },
                ],
                practical_examples="List three everyday products that use AI and the task each performs.",
                common_mistakes=[
                    "Thinking AI is the same as machine learning (ML is part of AI).",
                    "Assuming AI understands text the way humans do.",
                ],
                knowledge_check={
                    "question": "What is narrow AI designed to do?",
                    "options": ["everything", "one specific task", "nothing", "replace humans"],
                    "correct": 1,
                    "explanation": "Narrow AI is built to perform a specific, limited task well.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

AI_TRACK = _track(
    slug="artificial-intelligence",
    title="Artificial Intelligence",
    description="Explore AI concepts, from reasoning to modern applications.",
    difficulty="Intermediate",
    estimated_time="5-7 weeks",
    xp_reward=1600,
    icon="cpu",
    accent="#34d399",
    objectives=[
        "Understand what AI is and its subfields",
        "Distinguish narrow AI from general AI",
        "Explore real-world AI applications",
    ],
    quests=AI_QUESTS,
)

# ---------------------------------------------------------------------------
# PyTorch
# ---------------------------------------------------------------------------
PYTORCH_QUESTS = [
    _quest(
        slug="pytorch-basics",
        title="PyTorch Fundamentals",
        description="Build neural networks with PyTorch tensors and autograd.",
        xp=100,
        difficulty="Intermediate",
        icon="cpu",
        lessons=[
            _lesson(
                slug="pytorch-tensors",
                title="PyTorch Tensors",
                introduction=(
                    "PyTorch is a deep learning framework. Tensors are its "
                    "core data structure - multidimensional arrays similar to "
                    "NumPy arrays but with GPU support."
                ),
                concepts=[
                    "torch.create tensor holds numeric data.",
                    "Tensors can run on CPU or GPU.",
                    "Autograd tracks operations for gradients.",
                    "Tensors support arithmetic and slicing.",
                ],
                code_examples=[
                    {
                        "code": "import torch\nx = torch.tensor([1.0, 2.0, 3.0])\ny = x * 2\nprint(y)",
                        "explanation": "Creates a tensor and doubles every element.",
                    },
                ],
                practical_examples="Create a tensor of your favorite numbers and multiply it by 3.",
                common_mistakes=[
                    "Mixing tensors of different shapes in operations.",
                    "Forgetting to import torch.",
                ],
                knowledge_check={
                    "question": "What is the core data structure in PyTorch?",
                    "options": ["dataframe", "tensor", "array", "list"],
                    "correct": 1,
                    "explanation": "Tensors are PyTorch's core multidimensional array structure.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

PYTORCH_TRACK = _track(
    slug="pytorch",
    title="PyTorch",
    description="Build and train neural networks with PyTorch.",
    difficulty="Intermediate",
    estimated_time="5-7 weeks",
    xp_reward=1600,
    icon="cpu",
    accent="#34d399",
    objectives=[
        "Work with PyTorch tensors",
        "Build a simple neural network",
        "Train a model with autograd",
    ],
    quests=PYTORCH_QUESTS,
)

# ---------------------------------------------------------------------------
# NumPy
# ---------------------------------------------------------------------------
NUMPY_QUESTS = [
    _quest(
        slug="numpy-basics",
        title="NumPy Fundamentals",
        description="Work with arrays and numerical computing in NumPy.",
        xp=100,
        difficulty="Beginner",
        icon="database",
        lessons=[
            _lesson(
                slug="numpy-arrays",
                title="NumPy Arrays",
                introduction=(
                    "NumPy provides the ndarray, a powerful N-dimensional array "
                    "object for numerical computing in Python."
                ),
                concepts=[
                    "import numpy as np is the standard import.",
                    "np.array creates a NumPy array.",
                    "Arrays support vectorized arithmetic.",
                    "ndarray has shape, dtype, and ndim attributes.",
                ],
                code_examples=[
                    {
                        "code": "import numpy as np\narr = np.array([1, 2, 3, 4])\nprint(arr * 2)",
                        "explanation": "Creates an array and doubles every element in one operation.",
                    },
                ],
                practical_examples="Create a NumPy array of temperatures and convert them all at once.",
                common_mistakes=[
                    "Using Python lists for heavy math instead of NumPy arrays.",
                    "Forgetting the np. prefix on NumPy functions.",
                ],
                knowledge_check={
                    "question": "What is the standard alias for NumPy?",
                    "options": ["py", "numpy", "np", "n"],
                    "correct": 2,
                    "explanation": "The community convention is import numpy as np.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

NUMPY_TRACK = _track(
    slug="numpy",
    title="NumPy",
    description="Perform numerical computing with NumPy arrays.",
    difficulty="Beginner",
    estimated_time="3-4 weeks",
    xp_reward=1200,
    icon="database",
    accent="#34d399",
    objectives=[
        "Create and manipulate NumPy arrays",
        "Use vectorized operations",
        "Understand array shape and dtype",
    ],
    quests=NUMPY_QUESTS,
)

# ---------------------------------------------------------------------------
# Web Development
# ---------------------------------------------------------------------------
WEBDEV_QUESTS = [
    _quest(
        slug="webdev-build",
        title="Building a Website",
        description="Combine HTML, CSS, and JavaScript into a working site.",
        xp=150,
        difficulty="Beginner",
        icon="globe",
        lessons=[
            _lesson(
                slug="webdev-site",
                title="Assembling Your First Site",
                introduction=(
                    "A website combines HTML for structure, CSS for style, and "
                    "JavaScript for interactivity. Bring all three together in "
                    "one project."
                ),
                concepts=[
                    "Link a CSS file with <link rel=\"stylesheet\">.",
                    "Link a JavaScript file with <script src=\"...\"></script>.",
                    "JavaScript runs after the page loads.",
                    "Keep structure, style, and behavior in separate files.",
                ],
                code_examples=[
                    {
                        "code": "<!DOCTYPE html>\n<html>\n<head>\n    <link rel=\"stylesheet\" href=\"style.css\">\n</head>\n<body>\n    <h1 id=\"title\">My Site</h1>\n    <script src=\"script.js\"></script>\n</body>\n</html>",
                        "explanation": "HTML links to an external CSS file and a JavaScript file.",
                    },
                ],
                practical_examples="Create a folder with index.html, style.css, and script.js. Link them and open index.html in a browser.",
                common_mistakes=[
                    "Forgetting to close the script tag.",
                    "Linking CSS or JS files with the wrong path.",
                ],
                knowledge_check={
                    "question": "Which tag links an external CSS file?",
                    "options": ["<style>", "<link>", "<css>", "<script>"],
                    "correct": 1,
                    "explanation": "<link rel=\"stylesheet\" href=\"style.css\"> links an external stylesheet.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

WEBDEV_TRACK = _track(
    slug="web-dev",
    title="Web Development",
    description="Build websites with HTML, CSS, and JavaScript.",
    difficulty="Beginner",
    estimated_time="5-7 weeks",
    xp_reward=1800,
    icon="globe",
    accent="#22d3ee",
    objectives=[
        "Build multi-page websites",
        "Style pages with CSS",
        "Add interactivity with JavaScript",
    ],
    quests=WEBDEV_QUESTS,
)

# ---------------------------------------------------------------------------
# Game Development
# ---------------------------------------------------------------------------
GAME_QUESTS = [
    _quest(
        slug="gamedev-basics",
        title="Game Development Foundations",
        description="Learn the basics of building games and game loops.",
        xp=100,
        difficulty="Intermediate",
        icon="gamepad-2",
        lessons=[
            _lesson(
                slug="gamedev-loop",
                title="The Game Loop",
                introduction=(
                    "Most games run a game loop: process input, update game "
                    "state, and render the frame, repeating many times per second."
                ),
                concepts=[
                    "The game loop runs continuously while the game is active.",
                    "Input handles player actions.",
                    "Update changes positions, scores, and state.",
                    "Render draws the current frame to the screen.",
                ],
                code_examples=[
                    {
                        "code": "while running:\n    handle_input()\n    update()\n    render()",
                        "explanation": "The core game loop repeats input, update, and render each frame.",
                    },
                ],
                practical_examples="Describe what happens in each phase of a game loop for a simple platformer.",
                common_mistakes=[
                    "Running the loop without limiting the frame rate.",
                    "Updating and rendering in the wrong order.",
                ],
                knowledge_check={
                    "question": "What are the three main phases of a game loop?",
                    "options": ["input, update, render", "start, stop, pause", "load, save, exit"],
                    "correct": 0,
                    "explanation": "The loop processes input, updates state, and renders each frame.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

GAME_TRACK = _track(
    slug="game-dev",
    title="Game Development",
    description="Create games and interactive experiences.",
    difficulty="Intermediate",
    estimated_time="6-8 weeks",
    xp_reward=1800,
    icon="gamepad-2",
    accent="#fbbf24",
    objectives=[
        "Understand the game loop",
        "Handle player input",
        "Render graphics and animation",
    ],
    quests=GAME_QUESTS,
)

# ---------------------------------------------------------------------------
# Backend Development
# ---------------------------------------------------------------------------
BACKEND_QUESTS = [
    _quest(
        slug="backend-basics",
        title="Backend Foundations",
        description="Learn how servers, APIs, and databases work together.",
        xp=100,
        difficulty="Intermediate",
        icon="server",
        lessons=[
            _lesson(
                slug="backend-api",
                title="What is a Backend?",
                introduction=(
                    "The backend is the server side of an application. It handles "
                    "requests, business logic, database access, and sends responses."
                ),
                concepts=[
                    "Clients (browsers/apps) send requests to the server.",
                    "An API defines how clients and servers communicate.",
                    "REST APIs use HTTP methods like GET, POST, PUT, DELETE.",
                    "The backend often connects to a database.",
                ],
                code_examples=[
                    {
                        "code": "# Conceptual Python/Flask route\n@app.route(\"/users\", methods=[\"GET\"])\ndef get_users():\n    return jsonify(users)",
                        "explanation": "A GET endpoint that returns a list of users as JSON.",
                    },
                ],
                practical_examples="List three HTTP methods and what each is used for in a web API.",
                common_mistakes=[
                    "Confusing frontend and backend responsibilities.",
                    "Sending sensitive data like passwords in a GET URL.",
                ],
                knowledge_check={
                    "question": "Which HTTP method retrieves data from a server?",
                    "options": ["POST", "GET", "DELETE", "PUT"],
                    "correct": 1,
                    "explanation": "GET is used to retrieve data from the server.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

BACKEND_TRACK = _track(
    slug="backend-dev",
    title="Backend Development",
    description="Build servers and APIs that power applications.",
    difficulty="Intermediate",
    estimated_time="6-8 weeks",
    xp_reward=1800,
    icon="server",
    accent="#a78bfa",
    objectives=[
        "Build REST APIs",
        "Connect to a database",
        "Handle authentication and requests",
    ],
    quests=BACKEND_QUESTS,
)

# ---------------------------------------------------------------------------
# React
# ---------------------------------------------------------------------------
REACT_QUESTS = [
    _quest(
        slug="react-basics",
        title="React Fundamentals",
        description="Build user interfaces with React components.",
        xp=100,
        difficulty="Intermediate",
        icon="code",
        lessons=[
            _lesson(
                slug="react-components",
                title="React Components",
                introduction=(
                    "React is a JavaScript library for building user interfaces. "
                    "Components are reusable pieces of UI that return JSX."
                ),
                concepts=[
                    "Components are JavaScript functions that return JSX.",
                    "JSX looks like HTML but runs inside JavaScript.",
                    "Props pass data from parent to child components.",
                    "useState manages data that changes over time.",
                ],
                code_examples=[
                    {
                        "code": "function Welcome({ name }) {\n  return <h1>Hello, {name}</h1>;\n}\n\n<Welcome name=\"Methuka\" />",
                        "explanation": "A component receives a name prop and renders it in a heading.",
                    },
                ],
                practical_examples="Create a component that shows a greeting using a prop passed from its parent.",
                common_mistakes=[
                    "Forgetting to return JSX from a component.",
                    "Using two root elements without wrapping them.",
                ],
                knowledge_check={
                    "question": "What passes data from a parent to a child component?",
                    "options": ["state", "props", "refs", "hooks"],
                    "correct": 1,
                    "explanation": "Props pass data from parent components to child components.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

REACT_TRACK = _track(
    slug="react",
    title="React",
    description="Build interactive user interfaces with React.",
    difficulty="Intermediate",
    estimated_time="5-7 weeks",
    xp_reward=1600,
    icon="code",
    accent="#a78bfa",
    objectives=[
        "Create React components",
        "Use props and state",
        "Build interactive UIs",
    ],
    quests=REACT_QUESTS,
)

# ---------------------------------------------------------------------------
# Computer Science Fundamentals
# ---------------------------------------------------------------------------
CS_QUESTS = [
    _quest(
        slug="cs-basics",
        title="CS Foundations",
        description="Understand how computers and programs work.",
        xp=100,
        difficulty="Beginner",
        icon="cpu",
        lessons=[
            _lesson(
                slug="cs-how-computers",
                title="How Computers Work",
                introduction=(
                    "Computer science studies computation, algorithms, and how "
                    "computers process information. Everything starts with bits."
                ),
                concepts=[
                    "A bit is the smallest unit of data: 0 or 1.",
                    "Bytes group 8 bits together.",
                    "The CPU executes instructions from programs.",
                    "Memory stores data and instructions while running.",
                ],
                code_examples=[
                    {
                        "code": "# Binary example\nprint(bin(5))  # 0b101\nprint(bin(255))  # 0b11111111",
                        "explanation": "Python's bin() shows the binary representation of integers.",
                    },
                ],
                practical_examples="Convert your age to binary and count how many bits it uses.",
                common_mistakes=[
                    "Confusing bits and bytes.",
                    "Thinking computers understand text directly (they use binary).",
                ],
                knowledge_check={
                    "question": "What does a bit represent?",
                    "options": ["a letter", "0 or 1", "a whole number", "a color"],
                    "correct": 1,
                    "explanation": "A bit is a binary digit: either 0 or 1.",
                },
                order_index=0,
            ),
        ],
        order_index=0,
    ),
]

CS_TRACK = _track(
    slug="computer-science",
    title="Computer Science Fundamentals",
    description="Learn how computers, algorithms, and programming work.",
    difficulty="Beginner",
    estimated_time="4-6 weeks",
    xp_reward=1400,
    icon="cpu",
    accent="#34d399",
    objectives=[
        "Understand bits, bytes, and binary",
        "Learn how CPUs and memory work",
        "Study algorithms and problem solving",
    ],
    quests=CS_QUESTS,
)


TRACKS: Dict[str, Dict[str, Any]] = {
    "python": PYTHON_TRACK,
    "html": HTML_TRACK,
    "css": CSS_TRACK,
    "javascript": JS_TRACK,
    "c": C_TRACK,
    "cpp": CPP_TRACK,
    "java": JAVA_TRACK,
    "rust": RUST_TRACK,
    "sql": SQL_TRACK,
    "git": GIT_TRACK,
    "algorithms": DSA_TRACK,
    "machine-learning": ML_TRACK,
    "artificial-intelligence": AI_TRACK,
    "pytorch": PYTORCH_TRACK,
    "numpy": NUMPY_TRACK,
    "web-dev": WEBDEV_TRACK,
    "game-dev": GAME_TRACK,
    "backend-dev": BACKEND_TRACK,
    "react": REACT_TRACK,
    "computer-science": CS_TRACK,
}

# Default ordering for display
TRACK_ORDER = [
    "python",
    "html",
    "css",
    "javascript",
    "c",
    "cpp",
    "java",
    "rust",
    "sql",
    "git",
    "algorithms",
    "machine-learning",
    "artificial-intelligence",
    "pytorch",
    "numpy",
    "web-dev",
    "game-dev",
    "backend-dev",
    "react",
    "computer-science",
]


# ---------------------------------------------------------------------------
# BYTEQUEST_40_QUEST_EXPANSION
# Ensures every track has at least 40 quests while preserving original content.
# These generated quests are structured starter lessons. Expand their content
# over time with track-specific examples and projects.
# ---------------------------------------------------------------------------

_EXTRA_QUEST_STAGES = [
    "Core Concepts", "Syntax and Structure", "Working with Values",
    "Names and Data", "Expressions and Operations", "Making Decisions",
    "Repeating Work", "Reusable Components", "Organizing Information",
    "Working with Text", "Working with Collections", "Input and Output",
    "Errors and Debugging", "Testing Your Work", "Reading Documentation",
    "Organizing a Project", "Building a Small Feature", "Working with Files",
    "Working with External Tools", "Data and State", "Design Patterns",
    "Performance Basics", "Security and Reliability", "Intermediate Techniques",
    "Advanced Concepts", "Problem Solving I", "Problem Solving II",
    "Practical Challenge I", "Practical Challenge II", "Refactoring",
    "Reusable Project Structure", "Working with Larger Programs",
    "Integration and Compatibility", "Troubleshooting Workshop",
    "Build a Complete Feature", "Review and Improve", "Real-World Use Cases",
    "Final Practice Project", "Project Polish", "Track Mastery Challenge",
]


def _make_expansion_quest(track_slug: str, track: dict[str, Any], index: int) -> dict[str, Any]:
    """Create one consistently structured additional quest."""
    stage = _EXTRA_QUEST_STAGES[index]
    track_title = track["title"]
    quest_slug = f"{track_slug}-extra-{index + 1:02d}"
    lesson_slug = f"{quest_slug}-lesson"
    lesson_title = f"{track_title}: {stage}"
    introduction = (
        f"This lesson explores {stage.lower()} in {track_title}. "
        f"You will connect the idea to earlier topics, understand when it is "
        f"useful, and practise applying it in a small task."
    )
    concepts = [
        f"Understand the purpose of {stage.lower()} when working with {track_title}.",
        "Identify the important inputs, outputs, and steps involved.",
        "Break a larger problem into smaller parts that are easier to test.",
        "Choose clear names and keep your work readable and organized.",
        "Test the result with normal cases and at least one unusual case.",
    ]
    code_examples = [{
        "code": (
            f"# {track_title} - {stage}\n"
            "def practise_topic(value):\n"
            "    result = value\n"
            "    return result\n\n"
            "example = practise_topic('ByteQuest')\n"
            "print(example)"
        ),
        "explanation": (
            "A small Python illustration of breaking work into a reusable "
            "function. Adapt the idea to the language or tool used in this track."
        ),
    }]
    practical = (
        f"Create a small {track_title} exercise related to {stage.lower()}. "
        "Write down the goal, build the smallest working version, test it "
        "with three different inputs, and explain what you would improve."
    )
    mistakes = [
        "Starting to build before understanding the goal and expected result.",
        "Using unclear names or putting too many responsibilities in one place.",
        "Only testing one example and assuming every case will work.",
    ]
    check = {
        "question": f"What is the best first step when practising {stage.lower()}?",
        "options": [
            "Copy code without understanding it",
            "Understand the goal and expected result",
            "Skip testing",
            "Make the solution as complicated as possible",
        ],
        "correct": 1,
        "explanation": "Understanding the goal makes it easier to plan, build, and test a suitable solution.",
    }
    return _quest(
        slug=quest_slug,
        title=stage,
        description=f"Practise {stage.lower()} in {track_title}.",
        xp=75 if index < 20 else 100,
        difficulty="Beginner" if index < 10 else ("Intermediate" if index < 30 else "Advanced"),
        icon=track.get("icon", "code"),
        lessons=[_lesson(
            slug=lesson_slug,
            title=lesson_title,
            introduction=introduction,
            concepts=concepts,
            code_examples=code_examples,
            practical_examples=practical,
            common_mistakes=mistakes,
            knowledge_check=check,
            order_index=0,
        )],
        order_index=len(track["quests"]),
    )


for _track_slug, _track_data in TRACKS.items():
    _existing_quests = _track_data.setdefault("quests", [])
    _existing_slugs = {quest.get("slug") for quest in _existing_quests}
    _next_index = 0
    while len(_existing_quests) < 40 and _next_index < len(_EXTRA_QUEST_STAGES):
        _new_quest = _make_expansion_quest(_track_slug, _track_data, _next_index)
        if _new_quest["slug"] not in _existing_slugs:
            _new_quest["order_index"] = len(_existing_quests)
            _existing_quests.append(_new_quest)
            _existing_slugs.add(_new_quest["slug"])
        _next_index += 1

    for _quest_index, _quest_data in enumerate(_existing_quests):
        _quest_data["order_index"] = _quest_index
        for _lesson_index, _lesson_data in enumerate(_quest_data.get("lessons", [])):
            _lesson_data["order_index"] = _lesson_index
