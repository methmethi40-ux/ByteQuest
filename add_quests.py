"""Add more quests to each track efficiently."""
import sys
sys.path.insert(0, '.')
from byteQuest.data.tracks import _quest, _lesson, TRACKS, TRACK_ORDER

# Helper to create a simple lesson quickly
def simple_lesson(slug, title, intro, code, explanation, question, options, correct, practical):
    return _lesson(
        slug=slug,
        title=title,
        introduction=intro,
        concepts=[f"{title} fundamentals."],
        code_examples=[{"code": code, "explanation": explanation}],
        practical_examples=practical,
        common_mistakes=["Syntax error.", "Forgot to run the code."],
        knowledge_check={
            "question": question,
            "options": options,
            "correct": correct,
            "explanation": "Review the example above.",
        },
        order_index=0,
    )

# Python additional quests
python_quests = [
    _quest("python-lists", "Lists and Tuples", "Work with ordered collections.", 100, "Beginner", "list", [
        simple_lesson("py-lists-intro", "Lists", "Lists store ordered, mutable items.", "fruits = [\"apple\", \"banana\", \"cherry\"]\nprint(fruits[0])\nfruits.append(\"date\")", "Creates a list and appends an item.", "What does fruits[0] return?", ["\"apple\"", "\"banana\"", "\"cherry\"", "0"], 0, "Create a list of 3 numbers and print the first."),
    ], 0),
    _quest("python-dicts", "Dictionaries and Sets", "Store key-value pairs and unique items.", 100, "Beginner", "database", [
        simple_lesson("py-dicts-intro", "Dictionaries", "Dictionaries map keys to values.", "user = {\"name\": \"Methuka\", \"age\": 22}\nprint(user[\"name\"])", "Accesses a dictionary value by key.", "How do you get user[\"name\"]?", ["user.name", "user[\"name\"]", "user->name", "user.name()"], 1, "Create a dictionary with your name and city."),
    ], 1),
    _quest("python-oop", "Object-Oriented Programming", "Build classes and objects.", 200, "Intermediate", "cpu", [
        simple_lesson("py-oop-intro", "Classes", "Classes define blueprints for objects.", "class Dog:\n    def __init__(self, name):\n        self.name = name\n    def bark(self):\n        return \"Woof!\"\nd = Dog(\"Buddy\")\nprint(d.bark())", "Defines a class with an init and method.", "What is self used for?", ["Instance reference", "Global var", "Constant", "Function"], 0, "Create a class Car with a model attribute."),
    ], 2),
    _quest("python-files", "File Handling", "Read and write files.", 100, "Beginner", "file-text", [
        simple_lesson("py-files-intro", "File I/O", "Open files to read or write text.", "with open(\"notes.txt\", \"w\") as f:\n    f.write(\"Hello ByteQuest\")\nwith open(\"notes.txt\", \"r\") as f:\n    print(f.read())", "Writes then reads a file using with.", "Which mode writes to a file?", ["r", "w", "x", "a"], 1, "Write your name to a file and read it back."),
    ], 3),
    _quest("python-errors", "Error Handling", "Catch exceptions with try/except.", 125, "Beginner", "alert-triangle", [
        simple_lesson("py-errors-intro", "Try/Except", "Handle errors gracefully.", "try:\n    x = 1 / 0\nexcept ZeroDivisionError:\n    print(\"Cannot divide by zero\")", "Catches division by zero.", "Which keyword catches errors?", ["catch", "except", "handle", "error"], 1, "Wrap a risky operation in try/except."),
    ], 4),
    _quest("python-modules", "Modules and Imports", "Reuse code from modules.", 100, "Beginner", "package", [
        simple_lesson("py-modules-intro", "Import", "Import modules to reuse code.", "import math\nprint(math.sqrt(16))", "Imports math and uses sqrt.", "Which imports the math module?", ["use math", "include math", "import math", "require math"], 2, "Import random and print a random number."),
    ], 5),
    _quest("python-projects", "Python Projects", "Build a small capstone project.", 300, "Intermediate", "award", [
        simple_lesson("py-projects-intro", "Capstone", "Combine skills into a project.", "print(\"Welcome to your project!\")\nname = input(\"What is your name? \")\nprint(f\"Hello, {name}\")", "Uses input and f-strings.", "What does input() do?", ["Prints text", "Gets user input", "Calculates math", "Opens a file"], 1, "Build a program that greets the user by name."),
    ], 6),
]

# Add to python track
for q in python_quests:
    TRACKS["python"]["quests"].append(q)

print(f"Python now has {len(TRACKS['python']['quests'])} quests")
