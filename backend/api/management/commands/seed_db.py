from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from api.models import Question

User = get_user_model()

class Command(BaseCommand):
    help = "Seeds the database with expanded users and questions"

    def handle(self, *args, **options):
        self.stdout.write("Expanding database questions repository with structured MCQs and multi-language coding questions...")
        
        # 1. Create Core Users
        admin_email = "admin@interviewprep.com"
        candidate_email = "candidate@interviewprep.com"
        
        if not User.objects.filter(email=admin_email).exists():
            User.objects.create_superuser(email=admin_email, name="Admin Manager", password="Password123")
            self.stdout.write(self.style.SUCCESS(f"Created admin: {admin_email}"))
            
        if not User.objects.filter(email=candidate_email).exists():
            User.objects.create_user(email=candidate_email, name="John Doe", password="Password123", role="candidate")
            self.stdout.write(self.style.SUCCESS(f"Created candidate: {candidate_email}"))

        # Clear existing questions
        Question.objects.all().delete()
        self.stdout.write("Cleared old question list.")

        questions_dataset = []

        # Helper to add MCQ
        def add_mcq(title, topic, difficulty, description, options, answer):
            questions_dataset.append(Question(
                title=title,
                topic=topic,
                difficulty=difficulty,
                question_type="multiple_choice",
                description=description,
                test_cases=options,
                answer=answer
            ))

        # Helper to add Coding
        def add_coding(title, topic, difficulty, description, cases, starter_code, solution_code):
            ans = starter_code + "\n# --- SOLUTION ---\n" + solution_code
            questions_dataset.append(Question(
                title=title,
                topic=topic,
                difficulty=difficulty,
                question_type="coding",
                description=description,
                test_cases=cases,
                answer=ans
            ))

        # ==========================================
        # 1. PYTHON (8 Coding, 7 MCQs)
        # ==========================================
        # Coding
        add_coding("Reverse a String", "Python", "Easy", 
                   "Write a Python script that takes a string `s = \"python\"` and prints its reversed form.",
                   [{"input": "", "output": "nohtyp"}],
                   "s = \"python\"\n# Write your code here to reverse and print s\n",
                   "s = \"python\"\nprint(s[::-1])")

        add_coding("Find Largest Number", "Python", "Easy", 
                   "Write a Python script that finds the maximum number from the list `nums = [10, 25, 40, 12]` and prints it.",
                   [{"input": "", "output": "40"}],
                   "nums = [10, 25, 40, 12]\n# Write your code here to print the max value\n",
                   "nums = [10, 25, 40, 12]\nprint(max(nums))")

        add_coding("Palindrome String check", "Python", "Easy", 
                   "Write a Python script that checks if `s = \"madam\"` is a palindrome. Output should be `True` or `False`.",
                   [{"input": "", "output": "True"}],
                   "s = \"madam\"\n# Write your code here to check and print if s is a palindrome\n",
                   "s = \"madam\"\nprint(s == s[::-1])")

        add_coding("FizzBuzz Sequence", "Python", "Easy", 
                   "Write a Python script that prints integers from 1 to 5, but prints 'Fizz' for multiples of 3, 'Buzz' for multiples of 5, and 'FizzBuzz' for multiples of both. Otherwise print the number.",
                   [{"input": "", "output": "1\n2\nFizz\n4\nBuzz"}],
                   "# Write your FizzBuzz code here\n",
                   "for i in range(1, 6):\n    if i % 15 == 0:\n        print('FizzBuzz')\n    elif i % 3 == 0:\n        print('Fizz')\n    elif i % 5 == 0:\n        print('Buzz')\n    else:\n        print(i)")

        add_coding("Vowel Counter", "Python", "Easy", 
                   "Write a Python script that counts and prints the number of vowels in `s = \"interview\"`.",
                   [{"input": "", "output": "4"}],
                   "s = \"interview\"\n# Write your code here to count and print the vowel count\n",
                   "s = \"interview\"\nprint(sum(1 for char in s if char in 'aeiouAEIOU'))")

        add_coding("Fibonacci Number", "Python", "Medium", 
                   "Write a Python script that computes and prints the 8th Fibonacci number (where F(0)=0, F(1)=1, F(2)=1, F(3)=2, etc.). Output should be `13`.",
                   [{"input": "", "output": "13"}],
                   "def fib(n):\n    # Calculate nth Fibonacci number\n    pass\n\nprint(fib(8))\n",
                   "def fib(n):\n    a, b = 0, 1\n    for _ in range(n):\n        a, b = b, a + b\n    return a\nprint(fib(8))")

        add_coding("Prime Number Check", "Python", "Medium", 
                   "Write a Python script that checks if `num = 29` is prime and prints `True` or `False`.",
                   [{"input": "", "output": "True"}],
                   "num = 29\n# Write code to print if num is prime\n",
                   "num = 29\nis_prime = num > 1 and all(num % i != 0 for i in range(2, int(num**0.5) + 1))\nprint(is_prime)")

        add_coding("Count Words in String", "Python", "Medium", 
                   "Write a Python script that counts the occurrences of words in `text = \"apple banana apple\"` and prints the count of 'apple'.",
                   [{"input": "", "output": "2"}],
                   "text = \"apple banana apple\"\n# Write code to print count of 'apple'\n",
                   "text = \"apple banana apple\"\nprint(text.split().count('apple'))")

        # MCQs
        add_mcq("List Comprehensions", "Python", "Easy", 
                "Which syntax correctly squares a list of numbers using a list comprehension?",
                ["[x**2 for x in nums]", "{x**2 for x in nums}", "(x**2 for x in nums)", "[x**2 in nums]"],
                "[x**2 for x in nums]")

        add_mcq("Python Decorators", "Python", "Medium", 
                "What is a Python decorator?",
                ["A function that modifies the behavior of another function", "A syntax for declaring classes", "A library for CSS styling", "A garbage collector hook"],
                "A function that modifies the behavior of another function")

        add_mcq("Python Generators", "Python", "Medium", 
                "What keyword is used inside a generator function to return values lazily?",
                ["yield", "return", "generate", "break"],
                "yield")

        add_mcq("Deep Copy vs Shallow Copy", "Python", "Hard", 
                "Which statement is true about `copy.deepcopy()`?",
                ["It recursively copies all nested objects, preventing side effects", "It only copies references of nested objects", "It is faster than shallow copy", "It doesn't support list objects"],
                "It recursively copies all nested objects, preventing side effects")

        add_mcq("Args and Kwargs", "Python", "Medium", 
                "In Python functions, *args and **kwargs represent what types respectively?",
                ["Tuple and Dictionary", "List and Set", "String and Integer", "Tuple and List"],
                "Tuple and Dictionary")

        add_mcq("Memory Management in Python", "Python", "Hard", 
                "What is the primary mechanism Python uses to free unreferenced objects?",
                ["Reference counting", "Mark-and-sweep", "Manual memory allocation", "De-fragmentation"],
                "Reference counting")

        add_mcq("Meta-programming in Python", "Python", "Extreme Hard", 
                "What is a metaclass in Python?",
                ["A class that defines the behavior and creation of other classes", "A subclass of an abstract class", "A class used to import metadata", "A global module decorator"],
                "A class that defines the behavior and creation of other classes")


        # ==========================================
        # 2. DJANGO (3 Coding, 12 MCQs)
        # ==========================================
        # Coding
        add_coding("Django Model Product", "Django", "Easy",
                   "Define a simple Django model named `Product` with a CharField `name` (max_length=100) and a DecimalField `price` (max_digits=10, decimal_places=2).",
                   [],
                   "from django.db import models\n# Write your Product model here\n",
                   "from django.db import models\nclass Product(models.Model):\n    name = models.CharField(max_length=100)\n    price = models.DecimalField(max_digits=10, decimal_places=2)")

        add_coding("Django View Return", "Django", "Medium",
                   "Write a Django function-based view named `hello_view` that takes a `request` argument and returns a `JsonResponse` containing `{\"status\": \"ok\"}`.",
                   [],
                   "from django.http import JsonResponse\n# Write hello_view here\n",
                   "from django.http import JsonResponse\ndef hello_view(request):\n    return JsonResponse({\"status\": \"ok\"})")

        add_coding("Django Custom Middleware", "Django", "Hard",
                   "Write a custom Django middleware class `RequestLoggingMiddleware` that prints 'Incoming request' inside `__call__` before calling `get_response`.",
                   [],
                   "class RequestLoggingMiddleware:\n    def __init__(self, get_response):\n        self.get_response = get_response\n    def __call__(self, request):\n        # Write logic here\n        pass\n",
                   "class RequestLoggingMiddleware:\n    def __init__(self, get_response):\n        self.get_response = get_response\n    def __call__(self, request):\n        print('Incoming request')\n        return self.get_response(request)")

        # MCQs
        add_mcq("MVT Architecture", "Django", "Easy",
                "What does Django's MVT stand for?",
                ["Model-View-Template", "Model-View-Transition", "Model-Variable-Template", "Metadata-View-Template"],
                "Model-View-Template")

        add_mcq("Django Middleware Routing", "Django", "Medium",
                "Where is middleware executed in Django?",
                ["Globally during request processing and response return", "Only in template rendering", "Directly inside SQL database queries", "Only when user authenticates"],
                "Globally during request processing and response return")

        add_mcq("Django ORM Queries", "Django", "Easy",
                "Which QuerySet method is used to exclude records matching a criteria?",
                ["exclude()", "filter_not()", "drop()", "remove()"],
                "exclude()")

        add_mcq("Custom Django Admin", "Django", "Medium",
                "How do you register a model in Django admin with custom list view headers?",
                ["By subclassing admin.ModelAdmin and registering it", "By defining list_view() inside models.Model", "By editing the admin.html file", "By running manage.py admin_headers"],
                "By subclassing admin.ModelAdmin and registering it")

        add_mcq("Django Context Processors", "Django", "Medium",
                "What does a Context Processor do in Django?",
                ["It returns a dictionary that is injected into all template context", "It speeds up database index lookup", "It handles secure HTTPS redirects", "It validates forms data"],
                "It returns a dictionary that is injected into all template context")

        add_mcq("Django Signals", "Django", "Hard",
                "Which signal is sent automatically after a model's save method completes?",
                ["post_save", "pre_save", "after_save", "post_commit"],
                "post_save")

        add_mcq("N+1 Query Problem in Django", "Django", "Hard",
                "How can you solve N+1 query loop problems for ForeignKey relationships in Django ORM?",
                ["select_related()", "prefetch_related()", "join_query()", "using raw SQL"],
                "select_related()")

        add_mcq("DRF Serializers", "Django", "Medium",
                "What is the main role of Serializers in Django REST Framework?",
                ["To convert model instances to JSON formats and validate inputs", "To encrypt API keys in transit", "To route API requests to views", "To compile static files"],
                "To convert model instances to JSON formats and validate inputs")

        add_mcq("Custom DRF Permissions", "Django", "Hard",
                "What class must you inherit from to create custom permissions in DRF views?",
                ["BasePermission", "IsAuthenticated", "APIView", "UserPermission"],
                "BasePermission")

        add_mcq("Django Settings Security", "Django", "Medium",
                "Which setting must be set to False in production for security?",
                ["DEBUG", "ALLOWED_HOSTS", "SECRET_KEY", "CORS_ALLOW_ALL_ORIGINS"],
                "DEBUG")

        add_mcq("Database Routers in Django", "Django", "Extreme Hard",
                "What setting specifies database routers in Django configurations?",
                ["DATABASE_ROUTERS", "DATABASES", "ROUTER_CLASSES", "DB_ROUTING"],
                "DATABASE_ROUTERS")

        add_mcq("Django Channels WebSockets", "Django", "Extreme Hard",
                "Which specification is used by Django Channels to handle WebSockets?",
                ["ASGI", "WSGI", "HTTP/2", "REST"],
                "ASGI")


        # ==========================================
        # 3. REACT (3 Coding, 12 MCQs)
        # ==========================================
        # Coding
        add_coding("React Counter Component", "React", "Easy",
                   "Write a simple React functional component `Counter` that maintains state `count` (starts at 0) and renders a button displaying `count`. Increment count by 1 on click.",
                   [],
                   "import React, { useState } from 'react';\nexport default function Counter() {\n  // Write component\n}\n",
                   "import React, { useState } from 'react';\nexport default function Counter() {\n  const [count, setCount] = useState(0);\n  return <button onClick={() => setCount(count + 1)}>{count}</button>;\n}")

        add_coding("React Toggle hook", "React", "Medium",
                   "Write a custom React hook `useToggle` that accepts an initial boolean value (default false) and returns an array with the value and a toggle function.",
                   [],
                   "import { useState } from 'react';\nexport function useToggle(initial = false) {\n  // Write hook\n}\n",
                   "import { useState } from 'react';\nexport function useToggle(initial = false) {\n  const [val, setVal] = useState(initial);\n  const toggle = () => setVal(!val);\n  return [val, toggle];\n}")

        add_coding("React useFetch Hook", "React", "Hard",
                   "Write a custom React hook `useFetch(url)` that takes a URL, performs a fetch request, and returns an object with `{ data, loading, error }`.",
                   [],
                   "import { useState, useEffect } from 'react';\nexport function useFetch(url) {\n  // Write custom hook logic here\n}\n",
                   "import { useState, useEffect } from 'react';\nexport function useFetch(url) {\n  const [data, setData] = useState(null);\n  const [loading, setLoading] = useState(true);\n  const [error, setError] = useState(null);\n  useEffect(() => {\n    fetch(url)\n      .then(res => res.json())\n      .then(data => { setData(data); setLoading(false); })\n      .catch(err => { setError(err); setLoading(false); });\n  }, [url]);\n  return { data, loading, error };\n}")

        # MCQs
        add_mcq("Virtual DOM", "React", "Easy",
                "How does the Virtual DOM optimize page rendering in React?",
                ["By diffing changes in memory and updating only the differences", "By bypassing HTML rendering completely", "By storing pages in LocalStorage", "By compressing DOM tree tags"],
                "By diffing changes in memory and updating only the differences")

        add_mcq("React state vs props", "React", "Easy",
                "What is the main difference between state and props in React?",
                ["State is internal and mutable; Props are read-only configuration inputs", "Props are managed internally; State is passed down", "State is static; Props are dynamic", "There is no difference"],
                "State is internal and mutable; Props are read-only configuration inputs")

        add_mcq("React useEffect Hooks", "React", "Medium",
                "What does an empty dependency array `[]` in `useEffect` enforce?",
                ["The effect runs exactly once after the initial render", "The effect runs on every update", "The effect runs only when unmounting", "The effect does not run at all"],
                "The effect runs exactly once after the initial render")

        add_mcq("React Context API", "React", "Medium",
                "What problem does the React Context API solve?",
                ["Prop drilling down multi-level component trees", "Directly querying the backend database", "Optimizing image load assets", "Enforcing strict type checking"],
                "Prop drilling down multi-level component trees")

        add_mcq("Higher Order Components", "React", "Hard",
                "What is a Higher-Order Component (HOC) in React?",
                ["A function that takes a component and returns an enhanced component", "A component with a high rendering hierarchy", "A class component that overrides state", "A hook that manages context"],
                "A function that takes a component and returns an enhanced component")

        add_mcq("React custom Hooks", "React", "Medium",
                "React custom hook function names must always start with what prefix?",
                ["use", "handle", "get", "custom"],
                "use")

        add_mcq("React.memo performance", "React", "Hard",
                "What does `React.memo` accomplish?",
                ["It memoizes a component to prevent re-rendering if its props are unchanged", "It stores state values in browser cache", "It formats inputs strings", "It lazy-loads bundle components"],
                "It memoizes a component to prevent re-rendering if its props are unchanged")

        add_mcq("Controlled vs Uncontrolled", "React", "Easy",
                "What is a controlled input element in React?",
                ["An element whose value is bound to and managed by React state", "An element controlled directly by vanilla JS document query", "An element with disabled editing", "A secure input for passwords"],
                "An element whose value is bound to and managed by React state")

        add_mcq("React Router setup", "React", "Medium",
                "Which component evaluates route paths and renders the first matching match in React Router?",
                ["Routes", "Link", "BrowserRouter", "Redirect"],
                "Routes")

        add_mcq("React Code Splitting", "React", "Hard",
                "Which combination is used to implement lazy loading of components in React?",
                ["React.lazy and Suspense", "useEffect and useState", "HOC and Context", "useMemo and useRef"],
                "React.lazy and Suspense")

        add_mcq("React Error Boundaries", "React", "Medium",
                "What lifecycle method is unique to class-based Error Boundary components?",
                ["componentDidCatch", "componentDidMount", "shouldComponentUpdate", "render"],
                "componentDidCatch")

        add_mcq("React Fiber Reconciler", "React", "Extreme Hard",
                "What is the core feature introduced in the React Fiber reconciler?",
                ["Incremental rendering (pausable and prioritize rendering updates)", "Direct browser DOM bypassing", "Removal of virtual DOM diffing", "Single thread blocking rendering"],
                "Incremental rendering (pausable and prioritize rendering updates)")


        # ==========================================
        # 4. JAVASCRIPT (4 Coding, 11 MCQs)
        # ==========================================
        # Coding
        add_coding("JavaScript Array Doubler", "JavaScript", "Easy",
                   "Write a JavaScript function `doubleArray(arr)` that takes an array of numbers and returns a new array with all numbers doubled.",
                   [{"input": "", "output": "2,4,6"}],
                   "function doubleArray(arr) {\n  // Write code here\n}\n\n// Test execution output check\nconsole.log(doubleArray([1, 2, 3]).join(','));\n",
                   "function doubleArray(arr) {\n  return arr.map(x => x * 2);\n}")

        add_coding("JavaScript Sum of Evens", "JavaScript", "Medium",
                   "Write a JavaScript function `sumOfEvens(arr)` that accepts an array of integers and returns the sum of all even numbers.",
                   [{"input": "", "output": "6"}],
                   "function sumOfEvens(arr) {\n  // Write code here\n}\n\nconsole.log(sumOfEvens([1, 2, 3, 4, 5]));\n",
                   "function sumOfEvens(arr) {\n  return arr.filter(x => x % 2 === 0).reduce((a, b) => a + b, 0);\n}")

        add_coding("JS Deep Flatten Array", "JavaScript", "Hard",
                   "Write a JavaScript function `flatten(arr)` that flattens a nested array of arbitrary depth.",
                   [{"input": "", "output": "1,2,3,4"}],
                   "function flatten(arr) {\n  // Write logic here\n}\n\nconsole.log(flatten([1, [2, [3, 4]]]).join(','));\n",
                   "function flatten(arr) {\n  return arr.reduce((acc, val) => acc.concat(Array.isArray(val) ? flatten(val) : val), []);\n}")

        add_coding("JS Custom Promise", "JavaScript", "Extreme Hard",
                   "Implement a simple Custom Promise class `MyPromise` that supports constructor resolve and a `.then()` method.",
                   [{"input": "", "output": "hello"}],
                   "class MyPromise {\n  // Implement Custom Promise logic\n}\n\nnew MyPromise((resolve) => resolve('hello')).then(val => console.log(val));\n",
                   "class MyPromise {\n  constructor(executor) {\n    this.callbacks = [];\n    const resolve = (val) => {\n      this.value = val;\n      this.callbacks.forEach(cb => cb(val));\n    };\n    executor(resolve);\n  }\n  then(callback) {\n    if (this.value !== undefined) {\n      callback(this.value);\n    } else {\n      this.callbacks.push(callback);\n    }\n    return this;\n  }\n}")

        # MCQs
        add_mcq("JavaScript Closures", "JavaScript", "Medium",
                "What is a closure in JavaScript?",
                ["A function that retains access to its outer lexical scope even after execution", "A mechanism that deletes unused script tags", "A method for terminating network requests", "A block of CSS rules"],
                "A function that retains access to its outer lexical scope even after execution")

        add_mcq("Let vs Var vs Const", "JavaScript", "Easy",
                "Which declaration statement is function-scoped rather than block-scoped?",
                ["var", "let", "const", "all of the above"],
                "var")

        add_mcq("JS Promises async/await", "JavaScript", "Medium",
                "What does the `await` keyword do inside an async function?",
                ["Pauses function execution until the promise resolves/rejects", "Saves values to browser cookies", "Terminates script processing", "Speeds up CPU speed"],
                "Pauses function execution until the promise resolves/rejects")

        add_mcq("JavaScript Event Loop", "JavaScript", "Hard",
                "Which queue has priority for execution in the Event Loop?",
                ["Microtask queue (Promises)", "Macrotask queue (setTimeout)", "Call Stack queue", "Layout queue"],
                "Microtask queue (Promises)")

        add_mcq("JS Prototypal Inheritance", "JavaScript", "Hard",
                "All JavaScript objects have a pointer pointing to another prototype object. What is this link?",
                ["__proto__", "prototype", "parent", "link"],
                "__proto__")

        add_mcq("JS Array Map Filter Reduce", "JavaScript", "Easy",
                "Which array method reduces a list of elements down to a single value?",
                ["reduce()", "map()", "filter()", "forEach()"],
                "reduce()")

        add_mcq("JS Currying", "JavaScript", "Medium",
                "What is function currying?",
                ["Translating a function of multiple arguments into a sequence of nested unary functions", "Compiling JavaScript script tags", "Running functions in parallel workers", "Encrypting parameter tokens"],
                "Translating a function of multiple arguments into a sequence of nested unary functions")

        add_mcq("JS Call Apply Bind", "JavaScript", "Medium",
                "Which method invokes a function immediately, specifying a 'this' context and accepting parameters as an array?",
                ["apply()", "call()", "bind()", "invoke()"],
                "apply()")

        add_mcq("JS Debouncing", "JavaScript", "Hard",
                "What is the core purpose of debouncing in JavaScript?",
                ["To limit the execution rate of an expensive function until inactivity passes", "To run multiple functions asynchronously", "To parse incoming JSON streams faster", "To compress script assets"],
                "To limit the execution rate of an expensive function until inactivity passes")

        add_mcq("JS Throttling", "JavaScript", "Hard",
                "How does throttling differ from debouncing?",
                ["Throttling limits execution to once per time window; debouncing waits for silence", "Throttling runs code in parallel", "Throttling blocks browser alerts", "They are identical"],
                "Throttling limits execution to once per time window; debouncing waits for silence")

        add_mcq("V8 Hidden Classes", "JavaScript", "Extreme Hard",
                "How does the V8 engine optimize object property access in JavaScript?",
                ["By utilizing Hidden Classes (Shapes/Maps) for offset locations", "By converting all objects to strings", "By running a background GC thread constantly", "By caching hash tables globally"],
                "By utilizing Hidden Classes (Shapes/Maps) for offset locations")


        # ==========================================
        # 5. SQL (4 Coding, 11 MCQs)
        # ==========================================
        # Coding
        add_coding("SQL Select All Users", "SQL", "Easy",
                   "Retrieve all column rows from the database table `users`.",
                   [{"input": "CREATE TABLE users (id INTEGER, name TEXT, email TEXT);\nINSERT INTO users VALUES (1,'Alice','alice@test.com'),(2,'Bob','bob@test.com');", "output": "1,Alice,alice@test.com\n2,Bob,bob@test.com"}],
                   "-- Write your query here\n",
                   "SELECT * FROM users;")

        add_coding("SQL Filter Products", "SQL", "Medium",
                   "Select the `name` column from the table `products` where `price` is greater than 50.",
                   [{"input": "CREATE TABLE products (id INTEGER, name TEXT, price REAL);\nINSERT INTO products VALUES (1,'Book',15.0),(2,'Shoes',80.0),(3,'Watch',120.0);", "output": "Shoes\nWatch"}],
                   "-- Write your query here\n",
                   "SELECT name FROM products WHERE price > 50;")

        add_coding("SQL Nth Highest Salary", "SQL", "Hard",
                   "Select the second highest salary from the `Employee` table. If there is no second highest, return NULL.",
                   [{"input": "CREATE TABLE Employee (id INT, salary INT);\nINSERT INTO Employee VALUES (1, 100), (2, 200), (3, 300);", "output": "200"}],
                   "-- Write query here\n",
                   "SELECT MAX(salary) FROM Employee WHERE salary < (SELECT MAX(salary) FROM Employee);")

        add_coding("SQL Cumulative Sum", "SQL", "Extreme Hard",
                   "Retrieve the cumulative sum of `amount` ordered by `date` for transactions in table `transactions`.",
                   [{"input": "CREATE TABLE transactions (id INT, amount INT, date TEXT);\nINSERT INTO transactions VALUES (1, 100, '2026-06-01'), (2, 50, '2026-06-02'), (3, 200, '2026-06-03');", "output": "100\n150\n350"}],
                   "-- Write query here\n",
                   "SELECT (SELECT SUM(t2.amount) FROM transactions t2 WHERE t2.date <= t1.date) FROM transactions t1 ORDER BY t1.date;")

        # MCQs
        add_mcq("Inner vs Left Join", "SQL", "Easy",
                "What is the difference between an INNER JOIN and a LEFT JOIN?",
                ["INNER JOIN returns matches only; LEFT JOIN returns all rows from left table plus right matches", "INNER JOIN returns all rows; LEFT JOIN returns matching columns", "LEFT JOIN is faster than INNER JOIN", "There is no difference"],
                "INNER JOIN returns matches only; LEFT JOIN returns all rows from left table plus right matches")

        add_mcq("Group By vs Having", "SQL", "Medium",
                "Which SQL clause is used to filter aggregated group results?",
                ["HAVING", "WHERE", "ORDER BY", "FILTER"],
                "HAVING")

        add_mcq("SQL Indexing", "SQL", "Medium",
                "What is a trade-off of adding a database index to a table?",
                ["Speeds up SELECT queries but slows down INSERT/UPDATE operations", "Speeds up write queries but slows down read queries", "Increases duplicate records", "Requires database restart"],
                "Speeds up SELECT queries but slows down INSERT/UPDATE operations")

        add_mcq("ACID Transactions", "SQL", "Hard",
                "What does the 'I' represent in database ACID transaction properties?",
                ["Isolation (ensures concurrent transactions execute independently)", "Integrity", "Iteration", "Inheritance"],
                "Isolation (ensures concurrent transactions execute independently)")

        add_mcq("Database Normalization", "SQL", "Medium",
                "A table is in 2NF if it is in 1NF and contains what characteristic?",
                ["No partial dependencies (non-key columns depend on primary key)", "No transitive dependencies", "No duplicate primary keys", "No NULL fields allowed"],
                "No partial dependencies (non-key columns depend on primary key)")

        add_mcq("Primary vs Unique Key", "SQL", "Easy",
                "What is a primary difference between a Primary Key and a Unique Key constraint?",
                ["Primary Key cannot contain NULL values; Unique Key allows one NULL value", "Unique Key is physically ordered", "Primary Key is optional", "Unique Key does not create indexes"],
                "Primary Key cannot contain NULL values; Unique Key allows one NULL value")

        add_mcq("SQL Aggregate Functions", "SQL", "Easy",
                "Which function returns the total number of rows in a query?",
                ["COUNT()", "SUM()", "MAX()", "AVG()"],
                "COUNT()")

        add_mcq("SQL Views", "SQL", "Medium",
                "What is a SQL View?",
                ["A virtual table representing the result of a saved query", "A database backup index file", "A tool for rendering HTML templates", "A query cache partition"],
                "A virtual table representing the result of a saved query")

        add_mcq("Stored Procedures", "SQL", "Hard",
                "What is a characteristic of SQL Stored Procedures?",
                ["They can execute transaction scripts and modify databases", "They must always return a value", "They cannot accept arguments", "They compile into CSS styles"],
                "They can execute transaction scripts and modify databases")

        add_mcq("SQL Injection protection", "SQL", "Medium",
                "How do parameterized query inputs block SQL injection vulnerabilities?",
                ["By isolating input literal data from SQL command structures", "By encrypting input text strings", "By converting SQL queries to HTML templates", "By blocking HTTP ports"],
                "By isolating input literal data from SQL command structures")

        add_mcq("SQL Triggers", "SQL", "Hard",
                "What is a SQL Trigger?",
                ["A procedure executed automatically in response to database modifications", "A manual backup script", "A foreign key connection index", "An alert in admin panel"],
                "A procedure executed automatically in response to database modifications")


        # ==========================================
        # 6. HTML (2 Coding, 13 MCQs)
        # ==========================================
        # Coding
        add_coding("HTML Heading Element", "HTML", "Easy",
                   "Write a simple HTML block containing a first-level heading (`h1`) with the text `Hello World`.",
                   [{"input": "", "output": "h1,hello world"}],
                   "<!-- Write your HTML code here -->\n",
                   "<h1>Hello World</h1>")

        add_coding("HTML Semantic Header", "HTML", "Hard",
                   "Write an HTML5 block containing a `header` element that wraps a `nav` bar with 3 anchor links.",
                   [{"input": "", "output": "header,nav,a"}],
                   "<!-- Write code here -->\n",
                   "<header>\n  <nav>\n    <a href='#'>Home</a>\n    <a href='#'>About</a>\n    <a href='#'>Contact</a>\n  </nav>\n</header>")

        # MCQs
        add_mcq("Semantic HTML tags", "HTML", "Easy",
                "Which of the following is a semantic HTML element?",
                ["<article>", "<div>", "<span>", "<b>"],
                "<article>")

        add_mcq("DOCTYPE purpose", "HTML", "Easy",
                "What is the purpose of <!DOCTYPE html> at the beginning of an HTML file?",
                ["To inform the browser to render the page in standard HTML5 mode", "To link external CSS files", "To import JavaScript modules", "To identify site charset"],
                "To inform the browser to render the page in standard HTML5 mode")

        add_mcq("HTML5 new features", "HTML", "Easy",
                "Which element was introduced in HTML5 for rendering crisp audio clips?",
                ["<audio>", "<sound>", "<media>", "<track>"],
                "<audio>")

        add_mcq("Canvas vs SVG", "HTML", "Medium",
                "What is a key difference between Canvas and SVG elements?",
                ["Canvas is raster/pixel based; SVG is vector/XML based", "Canvas scales crisply; SVG breaks on zoom", "SVG requires Node.js", "Canvas uses inline CSS styles only"],
                "Canvas is raster/pixel based; SVG is vector/XML based")

        add_mcq("SEO Meta Tags", "HTML", "Medium",
                "Which meta tag defines the viewport scaling for responsive page display on mobile screens?",
                ["<meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">", "<meta charset=\"UTF-8\">", "<meta name=\"description\">", "<meta http-equiv=\"refresh\">"],
                "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">")

        add_mcq("HTML Form validation", "HTML", "Easy",
                "Which attribute enforces that an input field must not be empty upon form submission?",
                ["required", "disabled", "validate", "empty"],
                "required")

        add_mcq("Anchor target blank security", "HTML", "Easy",
                "Why add `rel=\"noopener noreferrer\"` when using `target=\"_blank\"` on anchor tags?",
                ["To prevent security access of the window.opener reference", "To speed up image load processes", "To hide the URL string", "To enforce HTTPS security"],
                "To prevent security access of the window.opener reference")

        add_mcq("Block vs Inline elements", "HTML", "Easy",
                "Which element is inline-level rather than block-level?",
                ["<span>", "<div>", "<p>", "<section>"],
                "<span>")

        add_mcq("HTML iframe security", "HTML", "Hard",
                "Which attribute on iframe restricts scripts and form submissions inside it?",
                ["sandbox", "secure", "allow", "restricted"],
                "sandbox")

        add_mcq("HTML Web Accessibility alt", "HTML", "Medium",
                "What is the alt attribute primarily used for on `<img>` tags?",
                ["To supply descriptive text read by screen readers and displayed on broken link", "To resize images height", "To specify image source paths", "To overlay css text"],
                "To supply descriptive text read by screen readers and displayed on broken link")

        add_mcq("Shadow DOM", "HTML", "Extreme Hard",
                "What is a key feature of the Shadow DOM?",
                ["It isolates HTML/CSS rules inside web components", "It creates background worker threads", "It caches HTML pages locally", "It speeds up database updates"],
                "It isolates HTML/CSS rules inside web components")

        add_mcq("Data Attributes in HTML5", "HTML", "Medium",
                "How is the attribute `data-user-id=\"101\"` read in JavaScript dataset API?",
                ["element.dataset.userId", "element.dataset.user-id", "element.getAttribute(\"data\")", "element.userId"],
                "element.dataset.userId")

        add_mcq("HTML character entities", "HTML", "Easy",
                "What character entity represents the less-than symbol `<` in HTML?",
                ["&lt;", "&gt;", "&amp;", "&quot;"],
                "&lt;")


        # ==========================================
        # 7. CSS (2 Coding, 13 MCQs)
        # ==========================================
        # Coding
        add_coding("CSS Flexbox Center", "CSS", "Easy",
                   "Add styling rules inside `.container` to display its children using Flexbox and center them along the main axis.",
                   [{"input": "", "output": "display: flex,justify-content: center"}],
                   ".container {\n  /* Write rules here */\n}\n",
                   ".container {\n  display: flex;\n  justify-content: center;\n}")

        add_coding("CSS Grid Template", "CSS", "Hard",
                   "Write CSS rules inside `.grid-layout` to create a 3-column grid structure with a 10px gap.",
                   [{"input": "", "output": "display: grid,grid-template-columns"}],
                   ".grid-layout {\n  /* Write styling rules here */\n}\n",
                   ".grid-layout {\n  display: grid;\n  grid-template-columns: repeat(3, 1fr);\n  gap: 10px;\n}")

        # MCQs
        add_mcq("CSS Box Model", "CSS", "Easy",
                "What are the four layers of the CSS Box Model (inside out)?",
                ["Content, Padding, Border, Margin", "Content, Border, Padding, Margin", "Margin, Border, Padding, Content", "Content, Margin, Border, Padding"],
                "Content, Padding, Border, Margin")

        add_mcq("CSS Flexbox align-items", "CSS", "Easy",
                "Which Flexbox property aligns flex items along the cross-axis?",
                ["align-items", "justify-content", "flex-direction", "align-content"],
                "align-items")

        add_mcq("CSS Grid layout dimensions", "CSS", "Medium",
                "What is a major layout difference between Flexbox and CSS Grid?",
                ["Flexbox is one-dimensional; CSS Grid is two-dimensional", "Flexbox only works in dark mode", "CSS Grid is obsolete", "Flexbox is for tables only"],
                "Flexbox is one-dimensional; CSS Grid is two-dimensional")

        add_mcq("CSS Specificity rules", "CSS", "Medium",
                "Which selector category has the highest specificity weight in CSS?",
                ["Inline styles", "IDs", "Classes", "Elements"],
                "Inline styles")

        add_mcq("Position values in CSS", "CSS", "Easy",
                "Which position value holds an element relative to the browser viewport?",
                ["fixed", "absolute", "relative", "static"],
                "fixed")

        add_mcq("CSS Custom Variables", "CSS", "Medium",
                "What is the correct syntax to reference a declared custom CSS variable `--primary-color`?",
                ["var(--primary-color)", "val(--primary-color)", "$primary-color", "use(--primary-color)"],
                "var(--primary-color)")

        add_mcq("CSS Media Queries", "CSS", "Easy",
                "Which media query expression applies styles on screens narrower than 768px?",
                ["@media (max-width: 768px)", "@media (min-width: 768px)", "@screen (max-width: 768px)", "@viewport (width <= 768px)"],
                "@media (max-width: 768px)")

        add_mcq("CSS Transitions vs Animations", "CSS", "Medium",
                "What is the keyword for declaring keyframe rules in CSS animations?",
                ["@keyframes", "@transition", "@animate", "@motion"],
                "@keyframes")

        add_mcq("Z-index stacking context", "CSS", "Hard",
                "What element property change triggers a new stacking context in CSS layout?",
                ["opacity less than 1", "display block", "color black", "font-weight bold"],
                "opacity less than 1")

        add_mcq("Box-Sizing property", "CSS", "Easy",
                "What does `box-sizing: border-box` enforce?",
                ["Includes padding and border sizes inside the defined element width", "Excludes padding and border sizes", "Sets borders sizes to 0", "Forces absolute positioning"],
                "Includes padding and border sizes inside the defined element width")

        add_mcq("Tailwind CSS utility", "CSS", "Medium",
                "What is a core benefit of utility-first CSS frameworks like Tailwind?",
                ["Enables styling directly on HTML tags using pre-defined helper classes", "Eliminates browser runtime compiling", "Speeds up SQL queries", "Compiles JavaScript files"],
                "Enables styling directly on HTML tags using pre-defined helper classes")

        add_mcq("CSS pseudo-selectors", "CSS", "Medium",
                "Which selector targets the hover state of an anchor link?",
                ["a:hover", "a::hover", "a.hover", "a->hover"],
                "a:hover")

        add_mcq("CSS Container Queries", "CSS", "Extreme Hard",
                "How do Container Queries differ from Media Queries?",
                ["They evaluate parent container dimensions instead of viewport width", "They work without HTML tags", "They speed up CSS loads", "They are obsolete"],
                "They evaluate parent container dimensions instead of viewport width")


        # ==========================================
        # 8. DATA STRUCTURES (3 Coding, 12 MCQs)
        # ==========================================
        # Coding
        add_coding("DS Stack Push Pop", "Data Structures", "Medium",
                   "Complete the implementation of a Stack class in Python. Fill the `push`, `pop`, and `peek` methods.",
                   [{"input": "", "output": "3\n2\nFalse"}],
                   "class Stack:\n    def __init__(self):\n        self.items = []\n    def push(self, val):\n        pass\n    def pop(self):\n        pass\n    def peek(self):\n        pass\n\ns = Stack()\ns.push(2)\ns.push(3)\nprint(s.peek())\ns.pop()\nprint(s.peek())\nprint(len(s.items) == 0)\n",
                   "class Stack:\n    def __init__(self):\n        self.items = []\n    def push(self, val):\n        self.items.append(val)\n    def pop(self):\n        return self.items.pop() if self.items else None\n    def peek(self):\n        return self.items[-1] if self.items else None")

        add_coding("DS Invert Binary Tree", "Data Structures", "Hard",
                   "Write a Python function `invert_tree(root)` that inverts a binary tree and returns the root.",
                   [{"input": "", "output": "2\n3\n1"}],
                   "class Node:\n    def __init__(self, val, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef invert_tree(root):\n    # Write logic here\n    pass\n\nroot = Node(2, Node(1), Node(3))\ninvert_tree(root)\nprint(root.val)\nprint(root.left.val)\nprint(root.right.val)\n",
                   "def invert_tree(root):\n    if not root:\n        return None\n    root.left, root.right = root.right, root.left\n    invert_tree(root.left)\n    invert_tree(root.right)\n    return root")

        add_coding("DS Validate BST", "Data Structures", "Extreme Hard",
                   "Write a Python function `is_valid_bst(root)` that checks if a binary tree is a valid Binary Search Tree. Nodes have properties `val`, `left`, `right`.",
                   [{"input": "", "output": "True\nFalse"}],
                   "class Node:\n    def __init__(self, val, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef is_valid_bst(root, min_val=float('-inf'), max_val=float('inf')):\n    # Write logic here\n    pass\n\nt1 = Node(2, Node(1), Node(3))\nt2 = Node(2, Node(3), Node(1))\nprint(is_valid_bst(t1))\nprint(is_valid_bst(t2))\n",
                   "def is_valid_bst(root, min_val=float('-inf'), max_val=float('inf')):\n    if not root:\n        return True\n    if not (min_val < root.val < max_val):\n        return False\n    return is_valid_bst(root.left, min_val, root.val) and is_valid_bst(root.right, root.val, max_val)")

        # MCQs
        add_mcq("Array vs Linked List complexity", "Data Structures", "Easy",
                "What is the average time complexity of indexing an element in an Array vs a Singly Linked List?",
                ["O(1) for Array, O(N) for Linked List", "O(N) for Array, O(1) for Linked List", "O(1) for both", "O(log N) for Array, O(N) for Linked List"],
                "O(1) for Array, O(N) for Linked List")

        add_mcq("Stack LIFO logic", "Data Structures", "Easy",
                "What logical flow describes Stack operations?",
                ["LIFO (Last-In-First-Out)", "FIFO (First-In-First-Out)", "Random Access", "Linear indexing"],
                "LIFO (Last-In-First-Out)")

        add_mcq("Queue FIFO logic", "Data Structures", "Easy",
                "What logical flow describes Queue operations?",
                ["FIFO (First-In-First-Out)", "LIFO (Last-In-First-Out)", "B-Tree search", "Hash map buckets"],
                "FIFO (First-In-First-Out)")

        add_mcq("Binary Tree Inorder traversal", "Data Structures", "Medium",
                "Which binary tree traversal order returns elements of a Binary Search Tree in sorted order?",
                ["In-order traversal", "Pre-order traversal", "Post-order traversal", "Level-order traversal"],
                "In-order traversal")

        add_mcq("Hash Map collisions", "Data Structures", "Medium",
                "What is chaining in the context of Hash Map collisions?",
                ["Storing colliding entries inside linked lists at the bucket index", "Finding the next empty slot iteratively", "Re-hashing the key multiple times", "Throwing compile error"],
                "Storing colliding entries inside linked lists at the bucket index")

        add_mcq("Graph Representations space", "Data Structures", "Hard",
                "Which graph representation is more memory efficient for sparse graphs (few edges)?",
                ["Adjacency List", "Adjacency Matrix", "Incidence Matrix", "Edge Array grid"],
                "Adjacency List")

        add_mcq("Circular Queue index", "Data Structures", "Medium",
                "How does a Circular Queue reuse vacant space in its array?",
                ["By wrapping tail/head indices around using modulo arithmetic", "By resizing the array automatically", "By deleting middle elements", "By shifting all items left"],
                "By wrapping tail/head indices around using modulo arithmetic")

        add_mcq("Heap Data Structure properties", "Data Structures", "Hard",
                "In a Max-Heap represented as an array, what is the index of the left child of node at index `i`?",
                ["2*i + 1", "2*i", "2*i + 2", "i // 2"],
                "2*i + 1")

        add_mcq("Trie Data Structure usage", "Data Structures", "Hard",
                "What is the primary use case of a Trie (Prefix Tree)?",
                ["Fast prefix and auto-complete word searches in dictionaries", "Finding shortest paths in graphs", "Sorting large numeric lists", "Caching HTTP responses"],
                "Fast prefix and auto-complete word searches in dictionaries")

        add_mcq("AVL Tree Balance Factor", "Data Structures", "Extreme Hard",
                "What is the maximum allowed height difference balance factor of subtrees in AVL Trees?",
                ["1", "0", "2", "3"],
                "1")

        add_mcq("Doubly Linked List", "Data Structures", "Easy",
                "What pointer links exist in Doubly Linked List nodes compared to Singly Linked Lists?",
                ["Previous and Next pointers", "Next pointers only", "Parent pointers", "No pointers"],
                "Previous and Next pointers")

        add_mcq("Segment Tree range query", "Data Structures", "Hard",
                "What is the time complexity of range queries and node updates in a Segment Tree?",
                ["O(log N)", "O(1)", "O(N)", "O(N log N)"],
                "O(log N)")


        # ==========================================
        # 9. ALGORITHMS (3 Coding, 12 MCQs)
        # ==========================================
        # Coding
        add_coding("Algo Binary Search", "Algorithms", "Medium",
                   "Implement binary search in Python. Given a sorted list `arr` and target `x`, return its index, or -1 if not found.",
                   [{"input": "", "output": "3\n-1"}],
                   "def binary_search(arr, x):\n    # Write logic here\n    pass\n\nprint(binary_search([1, 3, 5, 7, 9], 7))\nprint(binary_search([1, 3, 5, 7, 9], 4))\n",
                   "def binary_search(arr, x):\n    low, high = 0, len(arr) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if arr[mid] == x:\n            return mid\n        elif arr[mid] < x:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1")

        add_coding("Algo Merge Sort", "Algorithms", "Hard",
                   "Write a Python function `merge_sort(arr)` that sorts a list of numbers using the Merge Sort algorithm.",
                   [{"input": "", "output": "1,2,3,4,5"}],
                   "def merge_sort(arr):\n    # Write logic here\n    pass\n\nprint(','.join(str(x) for x in merge_sort([3, 1, 5, 2, 4])))\n",
                   "def merge_sort(arr):\n    if len(arr) <= 1:\n        return arr\n    mid = len(arr) // 2\n    left = merge_sort(arr[:mid])\n    right = merge_sort(arr[mid:])\n    \n    result = []\n    i = j = 0\n    while i < len(left) and j < len(right):\n        if left[i] < right[j]:\n            result.append(left[i])\n            i += 1\n        else:\n            result.append(right[j])\n            j += 1\n    result.extend(left[i:])\n    result.extend(right[j:])\n    return result")

        add_coding("Algo KMP Search", "Algorithms", "Extreme Hard",
                   "Write a Python function `kmp_search(text, pattern)` that returns the starting index of `pattern` in `text`, or -1 if not found.",
                   [{"input": "", "output": "2\n-1"}],
                   "def kmp_search(text, pattern):\n    # Write KMP search logic\n    pass\n\nprint(kmp_search('ABABDABACDABABCABIL', 'ABABC'))\nprint(kmp_search('ABABDABACDABABCABIL', 'XYZ'))\n",
                   "def kmp_search(text, pattern):\n    if not pattern:\n        return 0\n    # LPS table\n    lps = [0] * len(pattern)\n    length = 0\n    i = 1\n    while i < len(pattern):\n        if pattern[i] == pattern[length]:\n            length += 1\n            lps[i] = length\n            i += 1\n        else:\n            if length != 0:\n                length = lps[length - 1]\n            else:\n                lps[i] = 0\n                i += 1\n    i = j = 0\n    while i < len(text):\n        if text[i] == pattern[j]:\n            i += 1\n            j += 1\n        if j == len(pattern):\n            return i - j\n        elif i < len(text) and text[i] != pattern[j]:\n            if j != 0:\n                j = lps[j - 1]\n            else:\n                i += 1\n    return -1")

        # MCQs
        add_mcq("Merge Sort vs Quick Sort stability", "Algorithms", "Medium",
                "Which sorting algorithm guarantees stable sorting in O(N log N) time in worst-case scenarios?",
                ["Merge Sort", "Quick Sort", "Bubble Sort", "Heap Sort"],
                "Merge Sort")

        add_mcq("Recursion base case", "Algorithms", "Easy",
                "What happens if a recursive function does not define a base case?",
                ["Infinite recursion leading to a stack overflow error", "It halts compilation", "It returns None immediately", "It executes in parallel"],
                "Infinite recursion leading to a stack overflow error")

        add_mcq("Dynamic Programming approach", "Algorithms", "Hard",
                "What is top-down memoization in Dynamic Programming?",
                ["Caching recursive calls in a lookup map to avoid recalculations", "Iteratively filling up a table from bottom states", "Dividing inputs into arrays", "None of the above"],
                "Caching recursive calls in a lookup map to avoid recalculations")

        add_mcq("Time Complexity sorting", "Algorithms", "Medium",
                "Which time complexity grows the slowest?",
                ["O(log N)", "O(N)", "O(N log N)", "O(N^2)"],
                "O(log N)")

        add_mcq("Greedy Algorithms Dijkstra", "Algorithms", "Hard",
                "Why can Dijkstra's shortest path algorithm fail on graphs with negative edge weights?",
                ["It assumes once a node is processed, its shortest path is final and cannot be improved", "It uses priority queues", "It only handles tree structures", "It is an NP-complete algorithm"],
                "It assumes once a node is processed, its shortest path is final and cannot be improved")

        add_mcq("BFS vs DFS traversal", "Algorithms", "Medium",
                "Which data structure is typically used to implement Breadth First Search (BFS)?",
                ["Queue", "Stack", "BST", "Priority Queue"],
                "Queue")

        add_mcq("Sliding Window technique", "Algorithms", "Hard",
                "What is the main goal of the sliding window algorithmic technique?",
                ["To convert nested O(N^2) loops into a single linear O(N) pass", "To resize browser windows", "To sort string arrays", "To cache HTTP tokens"],
                "To convert nested O(N^2) loops into a single linear O(N) pass")

        add_mcq("Two Pointers application", "Algorithms", "Medium",
                "Which problem is commonly solved in O(N) using two pointers?",
                ["Checking if a string is a palindrome", "Finding shortest path in a graph", "Evaluating binary trees height", "Sorting numeric lists"],
                "Checking if a string is a palindrome")

        add_mcq("Kadane's Algorithm usage", "Algorithms", "Extreme Hard",
                "What problem does Kadane's algorithm solve?",
                ["Maximum subarray sum in a 1D array", "All-pairs shortest paths", "Matrix multiplication", "String pattern matching"],
                "Maximum subarray sum in a 1D array")

        add_mcq("A* Search heuristic", "Algorithms", "Hard",
                "What is the cost function equation used in A* Search algorithm?",
                ["f(n) = g(n) + h(n)", "f(n) = g(n)", "f(n) = h(n)", "f(n) = g(n) * h(n)"],
                "f(n) = g(n) + h(n)")

        add_mcq("Bellman-Ford capability", "Algorithms", "Hard",
                "What is a main advantage of the Bellman-Ford algorithm over Dijkstra?",
                ["It can handle graphs with negative edge weights and detect negative cycles", "It is faster in execution time", "It uses less memory", "It works only on trees"],
                "It can handle graphs with negative edge weights and detect negative cycles")

        add_mcq("Sorting average complexity", "Algorithms", "Easy",
                "What is the average time complexity of Quick Sort?",
                ["O(N log N)", "O(N^2)", "O(N)", "O(log N)"],
                "O(N log N)")


        # ==========================================
        # 10. APTITUDE (15 MCQs)
        # ==========================================
        add_mcq("Train Speed Calculation", "Aptitude", "Easy", 
                "A train travels 120 km in 2 hours. What is its speed?", 
                ["40 km/hr", "50 km/hr", "60 km/hr", "80 km/hr"], 
                "60 km/hr")

        add_mcq("Discount and Price", "Aptitude", "Easy", 
                "A product costs ₹500 and gets a 10% discount. What is the final price?", 
                ["400", "450", "475", "490"], 
                "450")

        add_mcq("Simple Interest Calculation", "Aptitude", "Easy", 
                "Calculate simple interest on ₹1000 at 10% for 2 years.", 
                ["100", "150", "200", "250"], 
                "200")

        add_mcq("Train Passing Bridge", "Aptitude", "Medium", 
                "A 150m train passes a 250m bridge at 72 km/h. How long does it take?", 
                ["10 seconds", "15 seconds", "20 seconds", "25 seconds"], 
                "20 seconds")

        add_mcq("Work and Time", "Aptitude", "Medium", 
                "A does work in 10 days, B in 15 days. How long do they take together?", 
                ["4 days", "5 days", "6 days", "8 days"], 
                "6 days")

        add_mcq("Compound Interest", "Aptitude", "Medium", 
                "Find compound interest on ₹10000 at 10% for 2 years.", 
                ["2000", "2100", "2200", "2300"], 
                "2100")

        add_mcq("Percentage Change", "Aptitude", "Easy", 
                "Salary increases by 10% then decreases by 10%. Net percentage change?", 
                ["No change", "1% increase", "1% decrease", "2% decrease"], 
                "1% decrease")

        add_mcq("Ages Ratio", "Aptitude", "Easy", 
                "A and B ages ratio is 4:5. Sum is 36. Find A's age.", 
                ["12", "14", "16", "20"], 
                "16")

        add_mcq("Partnership Shares", "Aptitude", "Medium", 
                "A invests ₹2000, B ₹3000. Profit is ₹1000. Find A's share.", 
                ["300", "400", "500", "600"], 
                "400")

        add_mcq("Pipes and Cisterns", "Aptitude", "Medium", 
                "Pipe A fills in 4h, B empties in 6h. Time to fill if both open?", 
                ["8 hours", "10 hours", "12 hours", "14 hours"], 
                "12 hours")

        add_mcq("Boat and Stream", "Aptitude", "Hard", 
                "Boat speed is 8 km/h. Stream is 2 km/h. Speed upstream?", 
                ["4 km/h", "5 km/h", "6 km/h", "10 km/h"], 
                "6 km/h")

        add_mcq("Average Speed", "Aptitude", "Medium", 
                "Car goes at 40 km/h and returns at 60 km/h. Average speed?", 
                ["45 km/h", "48 km/h", "50 km/h", "52 km/h"], 
                "48 km/h")

        add_mcq("Mixtures Allegation", "Aptitude", "Hard", 
                "Mix sugar at ₹15/kg and ₹20/kg to get mix at ₹18/kg. Ratio?", 
                ["1:2", "2:3", "3:4", "1:1"], 
                "2:3")

        add_mcq("Permutations words", "Aptitude", "Hard", 
                "In how many ways can letters of 'CAT' be arranged?", 
                ["3", "4", "6", "8"], 
                "6")

        add_mcq("Probability Coins", "Aptitude", "Extreme Hard", 
                "Three coins are tossed. Probability of getting exactly 2 heads?", 
                ["1/8", "1/4", "3/8", "1/2"], 
                "3/8")


        # ==========================================
        # 11. REASONING (15 MCQs)
        # ==========================================
        add_mcq("Odd One Out Sequence", "Reasoning", "Easy", 
                "Find the odd one out from: 2, 4, 8, 16, 18.", 
                ["2", "8", "16", "18"], 
                "18")

        add_mcq("Letter Number Code", "Reasoning", "Medium", 
                "If CAT = 24 (C=3, A=1, T=20), then DOG = ?", 
                ["22", "24", "26", "28"], 
                "26")

        add_mcq("Number Series", "Reasoning", "Easy", 
                "Next term in series: 5, 10, 15, 20, ?", 
                ["22", "24", "25", "26"], 
                "25")

        add_mcq("Blood Relations", "Reasoning", "Easy", 
                "Pointing to a man, Ram said: 'His brother is my father's son'. Relation?", 
                ["Uncle / Nephew", "Brother", "Son", "Father"], 
                "Uncle / Nephew")

        add_mcq("Direction Vectors", "Reasoning", "Easy", 
                "Walk 10m North, turn right walk 5m, turn right walk 10m. Distance from start?", 
                ["0m", "5m", "10m", "15m"], 
                "5m")

        add_mcq("Syllogism check", "Reasoning", "Medium", 
                "Statements: All cats are dogs. All dogs are animals. Conclusion: Are all cats animals?", 
                ["Yes", "No", "Cannot be determined", "Some are"], 
                "Yes")

        add_mcq("Coding Word shifts", "Reasoning", "Medium", 
                "If ABC is coded as BCD, how is XYZ coded?", 
                ["YZA", "ZAB", "WXY", "BCD"], 
                "YZA")

        add_mcq("Analogy Comparison", "Reasoning", "Easy", 
                "Book is to Author as Song is to ?", 
                ["Singer", "Composer / Singer", "Producer", "Director"], 
                "Composer / Singer")

        add_mcq("Seating Arrangement", "Reasoning", "Hard", 
                "A, B, C, D sit in a circle facing center. A is right of B. C is between B and D. Who is right of D?", 
                ["A", "B", "C", "D"], 
                "A")

        add_mcq("Clock Hand Angle", "Reasoning", "Medium", 
                "What is the angle between clock hands at 3:00?", 
                ["60 degrees", "80 degrees", "90 degrees", "120 degrees"], 
                "90 degrees")

        add_mcq("Venn Diagrams overlap", "Reasoning", "Easy", 
                "Which overlaps: Men, Doctors, Authors?", 
                ["Overlapping intersection (some men are doctors and authors)", "No overlap", "Complete subset", "Disjoint groups"], 
                "Overlapping intersection (some men are doctors and authors)")

        add_mcq("Statement Assumption", "Reasoning", "Medium", 
                "Statement: 'Wear helmet while riding'. Assumption: Helmet saves lives?", 
                ["Yes", "No", "Partially", "None"], 
                "Yes")

        add_mcq("Logical Deduction Puzzle", "Reasoning", "Hard", 
                "A says B lies. B says C lies. C says A and B lie. Who tells the truth?", 
                ["A", "B", "C", "None"], 
                "B")

        add_mcq("Cube fold rules", "Reasoning", "Hard", 
                "A cube has faces 1-6. 1 is opposite 6, 2 is opposite 5. What is opposite 3?", 
                ["3", "4", "5", "6"], 
                "4")

        add_mcq("Matrix Grid search", "Reasoning", "Extreme Hard", 
                "Fill missing item: Row1: (2, 4, 8), Row2: (3, 9, 27), Row3: (4, 16, ?)", 
                ["32", "48", "64", "128"], 
                "64")


        # ==========================================
        # 12. ENGLISH (15 MCQs)
        # ==========================================
        add_mcq("Sentence Correction Grammar", "English", "Easy", 
                "Choose the correct sentence:\nA) He go to school daily.\nB) He goes to school daily.", 
                ["A", "B", "Both", "None"], 
                "B")

        add_mcq("Synonym Lookup Word", "English", "Easy", 
                "What is the synonym of the word 'Rapid'?", 
                ["Slow", "Fast", "Normal", "Heavy"], 
                "Fast")

        add_mcq("Antonym Lookup Word", "English", "Easy", 
                "What is the antonym of the word 'Ancient'?", 
                ["Modern", "Old", "Past", "Future"], 
                "Modern")

        add_mcq("Prepositions insertion", "English", "Easy", 
                "Fill blank: She is interested ___ coding.", 
                ["in", "at", "on", "to"], 
                "in")

        add_mcq("Conjunction connections", "English", "Easy", 
                "Fill blank: He ran fast ___ missed the bus.", 
                ["and", "but", "or", "so"], 
                "but")

        add_mcq("Articles selections", "English", "Easy", 
                "Fill blank: She wants to buy ___ apple.", 
                ["a", "an", "the", "none"], 
                "an")

        add_mcq("Active Passive Voice", "English", "Medium", 
                "Change to passive voice: 'She wrote a letter'.", 
                ["A letter was written by her.", "A letter is written by her.", "A letter has been written by her.", "A letter wrote by her."], 
                "A letter was written by her.")

        add_mcq("Direct Indirect Speech", "English", "Medium", 
                "Change to indirect speech: Ram said, 'I am coding'.", 
                ["Ram said that he was coding.", "Ram said he is coding.", "Ram said that he coded.", "Ram tells he is coding."], 
                "Ram said that he was coding.")

        add_mcq("Idiom Meaning", "English", "Medium", 
                "What does the idiom 'Bite the bullet' mean?", 
                ["To avoid conflict", "To face a difficult situation with courage.", "To run away", "To cry out loud"], 
                "To face a difficult situation with courage.")

        add_mcq("Syntax Spotting", "English", "Medium", 
                "Find error: 'Each of the students have completed the task'.", 
                ["Change 'have' to 'has'", "Change 'completed' to 'complete'", "Change 'students' to 'student'", "No error"], 
                "Change 'have' to 'has'")

        add_mcq("Spelling Correction", "English", "Easy", 
                "Which spelling is correct?", 
                ["Accommodate", "Acomodate", "Accomodate", "Acomodated"], 
                "Accommodate")

        add_mcq("Homophones context", "English", "Easy", 
                "Choose correct word: I want to write a letter.", 
                ["write", "right", "rite", "wright"], 
                "write")

        add_mcq("Subject Verb agreement", "English", "Medium", 
                "Fill blank: Either the teacher or the students ___ speaking.", 
                ["is", "are", "was", "were"], 
                "are")

        add_mcq("Subjunctive mood sentence", "English", "Extreme Hard", 
                "Identify correct subjunctive statement.", 
                ["If I was you", "If I were you", "If I am you", "If I will be you"], 
                "If I were you")

        add_mcq("Paragraph Ordering puzzle", "English", "Hard", 
                "Order sentences: P) Then he slept Q) He coded R) He ate dinner.", 
                ["P, Q, R", "Q, R, P", "R, P, Q", "Q, P, R"], 
                "Q, R, P")

        # Save all questions
        Question.objects.bulk_create(questions_dataset)
        self.stdout.write(self.style.SUCCESS(f"Successfully pre-seeded {len(questions_dataset)} interview questions across 12 topics. All conceptual questions are now MCQs, and coding challenges exist for all languages!"))
