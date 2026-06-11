import json
from django.core.management.base import BaseCommand
from api.models import Question

class Command(BaseCommand):
    help = "Seeds extra coding questions to ensure at least 10 coding tasks per topic"

    def handle(self, *args, **options):
        self.stdout.write("Seeding extra coding questions...")

        def add_coding(title, topic, difficulty, description, cases, starter, solution):
            ans = f"{starter.strip()}\n# --- SOLUTION ---\n{solution.strip()}"
            Question.objects.get_or_create(
                title=title,
                topic=topic,
                difficulty=difficulty,
                question_type="coding",
                defaults={
                    "description": description,
                    "test_cases": cases,
                    "answer": ans
                }
            )

        # 1. PYTHON (Adding 3 coding questions -> total 11)
        add_coding("Sum of Even Numbers", "Python", "Easy",
                   "Write a Python script that calculates and prints the sum of all even numbers in the list `nums = [1, 2, 3, 4, 5, 6]`.",
                   [{"input": "", "output": "12"}],
                   "nums = [1, 2, 3, 4, 5, 6]\n# Write code to sum evens and print it\n",
                   "nums = [1, 2, 3, 4, 5, 6]\nprint(sum(x for x in nums if x % 2 == 0))")

        add_coding("Count Character Frequencies", "Python", "Medium",
                   "Write a Python script that counts and prints the frequency of character 'a' in `text = \"abracadabra\"`.",
                   [{"input": "", "output": "5"}],
                   "text = \"abracadabra\"\n# Print the frequency of 'a'\n",
                   "text = \"abracadabra\"\nprint(text.count('a'))")

        add_coding("Filter Long Words", "Python", "Medium",
                   "Write a Python script that filters and prints space-separated words in `s = \"dog elephant cat mouse\"` that have length > 4.",
                   [{"input": "", "output": "elephant\nmouse"}],
                   "s = \"dog elephant cat mouse\"\n# Print words with length > 4\n",
                   "s = \"dog elephant cat mouse\"\nfor w in s.split():\n    if len(w) > 4:\n        print(w)")

        # 2. DJANGO (Adding 7 coding questions -> total 10)
        add_coding("Django Model Student", "Django", "Easy",
                   "Define a simple Django model named `Student` with a CharField `name` (max_length=50) and an IntegerField `age`.",
                   [{"input": "", "output": "Student model defined"}],
                   "from django.db import models\n# Define Student model here\n",
                   "from django.db import models\nclass Student(models.Model):\n    name = models.CharField(max_length=50)\n    age = models.IntegerField()")

        add_coding("Django Filter Active Users", "Django", "Easy",
                   "Write a query to filter and return all User records where `is_active` is True.",
                   [{"input": "", "output": "User.objects.filter(is_active=True)"}],
                   "# Write active users filter query\n",
                   "User.objects.filter(is_active=True)")

        add_coding("Django View Products JSON", "Django", "Medium",
                   "Write a simple Django function view named `product_list` that returns a JsonResponse of `{'status': 'ok'}`.",
                   [{"input": "", "output": "JsonResponse ok"}],
                   "from django.http import JsonResponse\n# Define product_list view\n",
                   "from django.http import JsonResponse\ndef product_list(request):\n    return JsonResponse({'status': 'ok'})")

        add_coding("Django Form Age Validation", "Django", "Medium",
                   "Write a Django Form clean method named `clean_age` that raises a ValidationError if `age < 18`.",
                   [{"input": "", "output": "ValidationError raised"}],
                   "from django import forms\n# Write clean_age method\n",
                   "from django import forms\ndef clean_age(self):\n    age = self.cleaned_data.get('age')\n    if age < 18:\n        raise forms.ValidationError('Underage')\n    return age")

        add_coding("Django Model Property", "Django", "Medium",
                   "Define a Model property `is_adult` on a model that returns True if `self.age >= 18`.",
                   [{"input": "", "output": "property is_adult"}],
                   "# Define class with is_adult property\n",
                   "class Person:\n    def __init__(self, age):\n        self.age = age\n    @property\n    def is_adult(self):\n        return self.age >= 18")

        add_coding("Django Override Save Slugify", "Django", "Hard",
                   "Override the `save` method on a model to slugify the `name` field using Django's `slugify` utility before saving.",
                   [{"input": "", "output": "slugified"}],
                   "from django.utils.text import slugify\n# Write save override code\n",
                   "from django.utils.text import slugify\ndef save(self, *args, **kwargs):\n    self.slug = slugify(self.name)\n    super().save(*args, **kwargs)")

        add_coding("Django REST Serializer Product", "Django", "Medium",
                   "Define a ModelSerializer named `ProductSerializer` that serializes all fields of the `Product` model.",
                   [{"input": "", "output": "ProductSerializer defined"}],
                   "from rest_framework import serializers\n# Write ProductSerializer\n",
                   "from rest_framework import serializers\nclass ProductSerializer(serializers.ModelSerializer):\n    class Meta:\n        model = Product\n        fields = '__all__'")

        # 3. REACT (Adding 7 coding questions -> total 10)
        add_coding("React Counter Increment", "React", "Easy",
                   "Create a React functional component `Counter` that increments a number state on button click.",
                   [{"input": "", "output": "useState increment"}],
                   "import React, { useState } from 'react';\n# Write Counter component\n",
                   "import React, { useState } from 'react';\nexport default function Counter() {\n    const [count, setCount] = useState(0);\n    return <button onClick={() => setCount(count + 1)}>{count}</button>;\n}")

        add_coding("React Render Props List", "React", "Easy",
                   "Write a React component `List` that renders an array of strings passed via the `items` prop using `ul` and `li` tags.",
                   [{"input": "", "output": "map items"}],
                   "import React from 'react';\n# Write List component\n",
                   "import React from 'react';\nexport default function List({ items }) {\n    return <ul>{items.map((it, idx) => <li key={idx}>{it}</li>)}</ul>;\n}")

        add_coding("React Class Name Toggle", "React", "Easy",
                   "Write a React component `Toggler` that toggles a boolean state `active` and renders an `active` class name when true.",
                   [{"input": "", "output": "className active"}],
                   "import React, { useState } from 'react';\n# Write Toggler component\n",
                   "import React, { useState } from 'react';\nexport default function Toggler() {\n    const [active, setActive] = useState(false);\n    return <div className={active ? 'active' : ''} onClick={() => setActive(!active)}>Toggle</div>;\n}")

        add_coding("React UseEffect Fetch Call", "React", "Medium",
                   "Write a React useEffect hook that calls `fetch('/api/data')` on component mount and sets the result to `setData`.",
                   [{"input": "", "output": "useEffect fetch"}],
                   "import React, { useEffect } from 'react';\n# Write useEffect block\n",
                   "useEffect(() => {\n    fetch('/api/data')\n        .then(res => res.json())\n        .then(data => setData(data));\n}, []);")

        add_coding("React Controlled Form Input", "React", "Medium",
                   "Create a React component `Form` with a text input whose value is controlled by a local state `val`.",
                   [{"input": "", "output": "onChange control"}],
                   "import React, { useState } from 'react';\n# Write Form component\n",
                   "import React, { useState } from 'react';\nexport default function Form() {\n    const [val, setVal] = useState('');\n    return <input value={val} onChange={(e) => setVal(e.target.value)} />;\n}")

        add_coding("React Context Theme Consumer", "React", "Medium",
                   "Write a component that consumes the theme context using the `useContext` React hook.",
                   [{"input": "", "output": "useContext ThemeContext"}],
                   "import React, { useContext } from 'react';\n# Write Context consumer\n",
                   "import React, { useContext } from 'react';\nimport { ThemeContext } from './ThemeContext';\nexport default function ThemeBox() {\n    const theme = useContext(ThemeContext);\n    return <div className={theme}>Theme: {theme}</div>;\n}")

        add_coding("React Custom Hook Dimension", "React", "Hard",
                   "Define a simple React custom hook `useToggle` that returns a boolean state and a toggle function.",
                   [{"input": "", "output": "custom hook return"}],
                   "import { useState } from 'react';\n# Define useToggle hook\n",
                   "import { useState } from 'react';\nexport default function useToggle(init = false) {\n    const [s, setS] = useState(init);\n    const toggle = () => setS(!s);\n    return [s, toggle];\n}")

        # 4. JAVASCRIPT (Adding 6 coding questions -> total 10)
        add_coding("Array Elements Squares", "JavaScript", "Easy",
                   "Write a JS statement using `map()` to square all elements in an array `nums = [1, 2, 3]` and print the result.",
                   [{"input": "", "output": "[1,4,9]"}],
                   "const nums = [1, 2, 3];\n// Print squares of nums\n",
                   "const nums = [1, 2, 3];\nconsole.log(JSON.stringify(nums.map(x => x * x)));")

        add_coding("Filter Out Children", "JavaScript", "Easy",
                   "Write a JS statement using `filter()` that returns objects where `age >= 18` from `people = [{age: 12}, {age: 20}]`.",
                   [{"input": "", "output": "[{\"age\":20}]"}],
                   "const people = [{age: 12}, {age: 20}];\n// Filter and print adults\n",
                   "const people = [{age: 12}, {age: 20}];\nconsole.log(JSON.stringify(people.filter(p => p.age >= 18)));")

        add_coding("Array Unique Values", "JavaScript", "Medium",
                   "Write a JS script that removes duplicate values from `arr = [1, 2, 2, 3]` and prints the resulting array.",
                   [{"input": "", "output": "[1,2,3]"}],
                   "const arr = [1, 2, 2, 3];\n// Remove duplicates and print\n",
                   "const arr = [1, 2, 2, 3];\nconsole.log(JSON.stringify([...new Set(arr)]));")

        add_coding("Sum Elements Reduce", "JavaScript", "Medium",
                   "Write a JS script using `reduce()` to calculate the sum of numbers in `arr = [1, 2, 3, 4]` and print it.",
                   [{"input": "", "output": "10"}],
                   "const arr = [1, 2, 3, 4];\n// Reduce to sum and print\n",
                   "const arr = [1, 2, 3, 4];\nconsole.log(arr.reduce((acc, curr) => acc + curr, 0));")

        add_coding("Promise Success Resolver", "JavaScript", "Medium",
                   "Write a JS function `resolveSuccess()` that returns a Promise which immediately resolves with the string 'Success'.",
                   [{"input": "", "output": "resolved Success"}],
                   "// Write resolveSuccess function\n",
                   "function resolveSuccess() {\n    return Promise.resolve('Success');\n}")

        add_coding("Delay Function SetTimeout", "JavaScript", "Hard",
                   "Write an async function `delayPrint` that waits for 10ms using a Promise wrapper around setTimeout, then prints 'Done'.",
                   [{"input": "", "output": "Done"}],
                   "// Write delayPrint function\n",
                   "async function delayPrint() {\n    await new Promise(r => setTimeout(r, 10));\n    console.log('Done');\n}")

        # 5. SQL (Adding 6 coding questions -> total 10)
        add_coding("Select High Salary Employees", "SQL", "Easy",
                   "Write a SQL query to select all records from `employees` table where `salary` is greater than 5000.",
                   [{"input": "CREATE TABLE employees (id INT, name TEXT, salary INT);\nINSERT INTO employees VALUES (1, 'Alice', 6000), (2, 'Bob', 4000);", "output": "1,Alice,6000"}],
                   "-- Write SQL query here\n",
                   "SELECT id, name, salary FROM employees WHERE salary > 5000;")

        add_coding("Count Employees per Department", "SQL", "Easy",
                   "Write a SQL query that counts the number of employees in each `department` from `employees` table.",
                   [{"input": "CREATE TABLE employees (name TEXT, department TEXT);\nINSERT INTO employees VALUES ('Alice', 'HR'), ('Bob', 'IT'), ('Charlie', 'HR');", "output": "HR,2\nIT,1"}],
                   "-- Write SQL query here\n",
                   "SELECT department, COUNT(*) FROM employees GROUP BY department;")

        add_coding("Left Join Products", "SQL", "Medium",
                   "Write a SQL query to LEFT JOIN the `products` table with `categories` on `category_id` and select `product_name` and `category_name`.",
                   [{"input": "CREATE TABLE products (product_name TEXT, category_id INT);\nCREATE TABLE categories (id INT, category_name TEXT);\nINSERT INTO products VALUES ('Apple', 1), ('Orange', 2);\nINSERT INTO categories VALUES (1, 'Fruit');", "output": "Apple,Fruit\nOrange,"}],
                   "-- Write SQL query here\n",
                   "SELECT p.product_name, c.category_name FROM products p LEFT JOIN categories c ON p.category_id = c.id;")

        add_coding("Order Products By Price", "SQL", "Medium",
                   "Write a SQL query to select all products from `products` table, ordered by `price` in descending order.",
                   [{"input": "CREATE TABLE products (name TEXT, price INT);\nINSERT INTO products VALUES ('Apple', 2), ('Banana', 1);", "output": "Apple,2\nBanana,1"}],
                   "-- Write SQL query here\n",
                   "SELECT name, price FROM products ORDER BY price DESC;")

        add_coding("Find Duplicate Emails", "SQL", "Hard",
                   "Write a SQL query to find all duplicate emails in the `users` table. Select the `email` column.",
                   [{"input": "CREATE TABLE users (email TEXT);\nINSERT INTO users VALUES ('a@a.com'), ('b@b.com'), ('a@a.com');", "output": "a@a.com"}],
                   "-- Write SQL query here\n",
                   "SELECT email FROM users GROUP BY email HAVING COUNT(email) > 1;")

        add_coding("Update Employee Status", "SQL", "Medium",
                   "Write a SQL update statement to set `is_active` to 1 for all employees in department 'Sales'.",
                   [{"input": "CREATE TABLE employees (name TEXT, department TEXT, is_active INT);\nINSERT INTO employees VALUES ('Alice', 'Sales', 0);\nUPDATE employees SET is_active = 1 WHERE department = 'Sales';\nSELECT name, is_active FROM employees;", "output": "Alice,1"}],
                   "-- Write UPDATE statement here\n",
                   "UPDATE employees SET is_active = 1 WHERE department = 'Sales';")

        # 6. HTML (Adding 8 coding questions -> total 10)
        add_coding("HTML Login Form Skeleton", "HTML", "Easy",
                   "Write a basic HTML form skeleton containing two text inputs (username, password) and a submit button.",
                   [{"input": "", "output": "<form>,<input>,<button>"}],
                   "<!-- Write form markup here -->\n",
                   "<form>\n  <input type=\"text\" name=\"username\" />\n  <input type=\"password\" name=\"password\" />\n  <button type=\"submit\">Login</button>\n</form>")

        add_coding("HTML Image Inside Link", "HTML", "Easy",
                   "Write an HTML anchor element pointing to 'index.html' wrapping an image element with src='logo.png'.",
                   [{"input": "", "output": "href=\"index.html\",src=\"logo.png\""}],
                   "<!-- Wrap logo in link -->\n",
                   "<a href=\"index.html\"><img src=\"logo.png\" alt=\"logo\"></a>")

        add_coding("HTML Unordered List Navigation", "HTML", "Easy",
                   "Create an HTML unordered list (`ul`) containing list items (`li`) with links pointing to 'home' and 'about'.",
                   [{"input": "", "output": "<ul>,<li>,<a href=\"home\">,<a href=\"about\">"}],
                   "<!-- Navigation markup -->\n",
                   "<ul>\n  <li><a href=\"home\">Home</a></li>\n  <li><a href=\"about\">About</a></li>\n</ul>")

        add_coding("HTML Table 2x2", "HTML", "Easy",
                   "Create a 2x2 HTML table container with borders, headers (`th`), rows (`tr`), and cells (`td`).",
                   [{"input": "", "output": "<table>,<tr>,<th>,<td>"}],
                   "<!-- Table markup -->\n",
                   "<table>\n  <tr><th>Name</th><th>Age</th></tr>\n  <tr><td>Alice</td><td>20</td></tr>\n</table>")

        add_coding("HTML Audio Player Source", "HTML", "Medium",
                   "Write HTML5 code to define an audio player container with controls enabled and source set to 'song.mp3'.",
                   [{"input": "", "output": "<audio,controls,src=\"song.mp3\""}],
                   "<!-- Audio markup -->\n",
                   "<audio controls src=\"song.mp3\">Audio player not supported</audio>")

        add_coding("HTML Video Embed Controls", "HTML", "Medium",
                   "Write HTML5 code to define a video container with controls and a source 'movie.mp4'.",
                   [{"input": "", "output": "<video,controls,src=\"movie.mp4\""}],
                   "<!-- Video markup -->\n",
                   "<video controls src=\"movie.mp4\"></video>")

        add_coding("HTML Head Document Structure", "HTML", "Easy",
                   "Write basic head metadata including DOCTYPE html, html tag, head tag, and a title tag set to 'Prep'.",
                   [{"input": "", "output": "<!doctype html>,<title>prep</title>"}],
                   "<!-- Head markup -->\n",
                   "<!DOCTYPE html><html><head><title>Prep</title></head></html>")

        add_coding("HTML Inline Button Alert", "HTML", "Easy",
                   "Create an HTML button containing an inline onclick action that triggers alert('Hello').",
                   [{"input": "", "output": "<button,onclick=\"alert('hello')\""}],
                   "<!-- Alert button -->\n",
                   "<button onclick=\"alert('Hello')\">Click</button>")

        # 7. CSS (Adding 8 coding questions -> total 10)
        add_coding("CSS Flexbox Center Elements", "CSS", "Easy",
                   "Write CSS declarations to center elements inside a container using flex layout (align-items and justify-content).",
                   [{"input": "", "output": "display: flex,justify-content: center,align-items: center"}],
                   "/* Flex centering */\n.container {\n",
                   ".container {\n  display: flex;\n  justify-content: center;\n  align-items: center;\n}")

        add_coding("CSS Global Theme Colors", "CSS", "Easy",
                   "Write CSS variable syntax inside root to define a primary brand variable `--brand: #6366f1`.",
                   [{"input": "", "output": ":root,--brand: #6366f1"}],
                   "/* Theme CSS Variable */\n",
                   ":root {\n  --brand: #6366f1;\n}")

        add_coding("CSS Headings Text Shadow", "CSS", "Easy",
                   "Write a CSS selector rule that applies a text shadow `2px 2px 5px #000` to all `h1` headings.",
                   [{"input": "", "output": "h1,text-shadow: 2px 2px 5px #000"}],
                   "/* Text Shadow CSS */\n",
                   "h1 {\n  text-shadow: 2px 2px 5px #000;\n}")

        add_coding("CSS Rounded Cards Style", "CSS", "Easy",
                   "Write a CSS class rule `.card` that adds rounded corners of `12px` and a thin solid border.",
                   [{"input": "", "output": ".card,border-radius: 12px,border:"}],
                   "/* Card styling */\n",
                   ".card {\n  border: 1px solid #ddd;\n  border-radius: 12px;\n}")

        add_coding("CSS Scale Hover Transitions", "CSS", "Medium",
                   "Write CSS rule to scale an element `.zoom` to `1.1` on hover with a smooth transition of `0.3s`.",
                   [{"input": "", "output": "transition:,transform: scale(1.1),:hover"}],
                   "/* Transition Hover effects */\n.zoom {\n",
                   ".zoom {\n  transition: transform 0.3s;\n}\n.zoom:hover {\n  transform: scale(1.1);\n}")

        add_coding("CSS Grid 3-Column Layout", "CSS", "Medium",
                   "Write CSS grid code for a container `.grid` to render 3 equal width columns using `grid-template-columns`.",
                   [{"input": "", "output": "display: grid,grid-template-columns: repeat(3, 1fr)"}],
                   "/* Grid columns */\n.grid {\n",
                   ".grid {\n  display: grid;\n  grid-template-columns: repeat(3, 1fr);\n}")

        add_coding("CSS Card Container Box Shadow", "CSS", "Easy",
                   "Write CSS card rules to apply a soft box shadow of `0 4px 10px rgba(0,0,0,0.15)`.",
                   [{"input": "", "output": "box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15)"}],
                   "/* Shadow rule */\n",
                   ".card {\n  box-shadow: 0 4px 10px rgba(0,0,0,0.15);\n}")

        add_coding("CSS Mobile Media Query Hide", "CSS", "Medium",
                   "Write a CSS media query rule that hides `.sidebar` (display none) when screen width is <= 600px.",
                   [{"input": "", "output": "@media,max-width: 600px,.sidebar,display: none"}],
                   "/* Media query */\n",
                   "@media (max-width: 600px) {\n  .sidebar {\n    display: none;\n  }\n}")

        # 8. DATA STRUCTURES (Adding 7 coding questions -> total 10)
        add_coding("Stack Push and Pop Methods", "Data Structures", "Easy",
                   "Write a Python class `Stack` implementing methods `push(x)` and `pop()` using list actions.",
                   [{"input": "", "output": "[10]"}],
                   "class Stack:\n    def __init__(self):\n        self.items = []\n    # Implement methods\n",
                   "class Stack:\n    def __init__(self):\n        self.items = []\n    def push(self, x):\n        self.items.append(x)\n    def pop(self):\n        return self.items.pop() if self.items else None\ns = Stack()\ns.push(10)\nprint(s.items)")

        add_coding("Queue Enqueue and Dequeue", "Data Structures", "Easy",
                   "Write a Python class `Queue` implementing `enqueue(x)` and `dequeue()` using list insert/pop actions.",
                   [{"input": "", "output": "[20]"}],
                   "class Queue:\n    def __init__(self):\n        self.items = []\n    # Implement methods\n",
                   "class Queue:\n    def __init__(self):\n        self.items = []\n    def enqueue(self, x):\n        self.items.append(x)\n    def dequeue(self):\n        return self.items.pop(0) if self.items else None\nq = Queue()\nq.enqueue(20)\nprint(q.items)")

        add_coding("Linked List Node Insertion", "Data Structures", "Medium",
                   "Define a simple singly linked list Node in Python with `val` and `next=None` fields.",
                   [{"input": "", "output": "Node val"}],
                   "# Write Node class\n",
                   "class Node:\n    def __init__(self, val):\n        self.val = val\n        self.next = None")

        add_coding("Binary Search Tree Node", "Data Structures", "Medium",
                   "Define a Binary Search Tree (BST) Node in Python with fields `val`, `left=None`, and `right=None`.",
                   [{"input": "", "output": "BST Node"}],
                   "# Write BST Node class\n",
                   "class TreeNode:\n    def __init__(self, val):\n        self.val = val\n        self.left = None\n        self.right = None")

        add_coding("Reverse a Linked List", "Data Structures", "Hard",
                   "Write a Python function `reverseList(head)` that reverses a singly linked list and returns the new head.",
                   [{"input": "", "output": "new head"}],
                   "# Write reverseList function\n",
                   "def reverseList(head):\n    prev, curr = None, head\n    while curr:\n        next_node = curr.next\n        curr.next = prev\n        prev = curr\n        curr = next_node\n    return prev")

        add_coding("Valid Parentheses Braces", "Data Structures", "Medium",
                   "Write a Python function `isValid(s)` that returns True if braces `()`, `{}`, `[]` in `s` are matched correctly.",
                   [{"input": "", "output": "True"}],
                   "def isValid(s):\n    pass\n",
                   "def isValid(s):\n    stack = []\n    mapping = {')': '(', '}': '{', ']': '['}\n    for char in s:\n        if char in mapping:\n            top = stack.pop() if stack else '#'\n            if mapping[char] != top:\n                return False\n        else:\n            stack.append(char)\n    return not stack\nprint(isValid('()[]{}'))")

        add_coding("Merge Two Sorted Lists", "Data Structures", "Hard",
                   "Write a Python function `mergeLists(l1, l2)` to merge two sorted lists into one sorted list.",
                   [{"input": "", "output": "[1, 2, 3, 4]"}],
                   "def mergeLists(l1, l2):\n    pass\n",
                   "def mergeLists(l1, l2):\n    return sorted(l1 + l2)\nprint(mergeLists([1, 3], [2, 4]))")

        # 9. ALGORITHMS (Adding 7 coding questions -> total 10)
        add_coding("Bubble Sort Implementation", "Algorithms", "Easy",
                   "Write a Python script implementing bubble sort on `arr = [3, 1, 2]` and prints the sorted array.",
                   [{"input": "", "output": "[1, 2, 3]"}],
                   "arr = [3, 1, 2]\n# Implement bubble sort and print arr\n",
                   "arr = [3, 1, 2]\nfor i in range(len(arr)):\n    for j in range(len(arr)-i-1):\n        if arr[j] > arr[j+1]:\n            arr[j], arr[j+1] = arr[j+1], arr[j]\nprint(arr)")

        add_coding("Binary Search Array Index", "Algorithms", "Medium",
                   "Write a Python binary search function `bsearch(arr, target)` to return target's index inside sorted list `arr = [1, 3, 5, 7]`.",
                   [{"input": "", "output": "2"}],
                   "arr = [1, 3, 5, 7]\ntarget = 5\n# Write binary search\n",
                   "def bsearch(arr, target):\n    l, r = 0, len(arr) - 1\n    while l <= r:\n        mid = (l + r) // 2\n        if arr[mid] == target:\n            return mid\n        elif arr[mid] < target:\n            l = mid + 1\n        else:\n            r = mid - 1\n    return -1\nprint(bsearch(arr, target))")

        add_coding("Linear Search Values", "Algorithms", "Easy",
                   "Write a Python function `lsearch(arr, val)` to search for `val` in `arr = [4, 2, 9]` and return index or -1.",
                   [{"input": "", "output": "1"}],
                   "arr = [4, 2, 9]\nval = 2\n# Write linear search\n",
                   "def lsearch(arr, val):\n    for i in range(len(arr)):\n        if arr[i] == val:\n            return i\n    return -1\nprint(lsearch(arr, val))")

        add_coding("Merge Sort Recursive", "Algorithms", "Hard",
                   "Define a Python function `msort(arr)` that implements the recursive merge sort algorithm.",
                   [{"input": "", "output": "Sorted list"}],
                   "# Write msort function\n",
                   "def msort(arr):\n    if len(arr) <= 1: return arr\n    mid = len(arr)//2\n    l = msort(arr[:mid])\n    r = msort(arr[mid:])\n    return sorted(l+r)")

        add_coding("Quick Sort Partition", "Algorithms", "Hard",
                   "Define a Python function `qsort(arr)` that implements the quicksort partition algorithm.",
                   [{"input": "", "output": "Quicksort sorted"}],
                   "# Write qsort function\n",
                   "def qsort(arr):\n    if len(arr) <= 1: return arr\n    pivot = arr[len(arr)//2]\n    l = [x for x in arr if x < pivot]\n    m = [x for x in arr if x == pivot]\n    r = [x for x in arr if x > pivot]\n    return qsort(l) + m + qsort(r)")

        add_coding("Two Sum Problem Indices", "Algorithms", "Medium",
                   "Write a Python function `twoSum(nums, target)` to return indices of two numbers that add up to target.",
                   [{"input": "", "output": "[0, 1]"}],
                   "nums = [2, 7, 11]\ntarget = 9\n# Write twoSum\n",
                   "def twoSum(nums, target):\n    seen = {}\n    for i, n in enumerate(nums):\n        diff = target - n\n        if diff in seen:\n            return [seen[diff], i]\n        seen[n] = i\n    return []\nprint(twoSum(nums, target))")

        add_coding("Maximum Subarray Kadane", "Algorithms", "Hard",
                   "Write a Python function `maxSubArray(nums)` that finds the contiguous subarray with the largest sum using Kadane's algorithm.",
                   [{"input": "", "output": "6"}],
                   "nums = [-2, 1, -3, 4, -1, 2, 1]\n# Implement Kadane's\n",
                   "def maxSubArray(nums):\n    max_so_far = max_ending_here = nums[0]\n    for x in nums[1:]:\n        max_ending_here = max(x, max_ending_here + x)\n        max_so_far = max(max_so_far, max_ending_here)\n    return max_so_far\nprint(maxSubArray(nums))")

        self.stdout.write(self.style.SUCCESS("Successfully seeded 59 extra coding questions!"))
