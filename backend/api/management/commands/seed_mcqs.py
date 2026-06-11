from django.core.management.base import BaseCommand
from api.models import Question

class Command(BaseCommand):
    help = "Seeds additional MCQ questions to ensure exactly 20 MCQs per topic"

    def handle(self, *args, **options):
        self.stdout.write("Seeding additional MCQs to ensure exactly 20 MCQs per topic...")

        # Data structure for new MCQs to add
        mcq_data = {
            "Python": [
                {
                    "title": "Python Garbage Collection",
                    "description": "Which module in Python provides access to the garbage collector?",
                    "options": ["gc", "garbage", "mem", "collect"],
                    "answer": "gc"
                },
                {
                    "title": "Python namespaces",
                    "description": "Which of the following is NOT a valid namespace in Python?",
                    "options": ["Global namespace", "Local namespace", "Built-in namespace", "Dynamic namespace"],
                    "answer": "Dynamic namespace"
                },
                {
                    "title": "Python GIL",
                    "description": "What does GIL stand for in Python?",
                    "options": ["Global Interpreter Lock", "Global Interface Link", "General Interpreter Logic", "Graphical Interface Loader"],
                    "answer": "Global Interpreter Lock"
                },
                {
                    "title": "Python pass statement",
                    "description": "What is the purpose of the 'pass' statement in Python?",
                    "options": ["It is a null operation used as a placeholder", "It terminates the loop", "It skips the next statement", "It returns value from a function"],
                    "answer": "It is a null operation used as a placeholder"
                },
                {
                    "title": "Python dict keys",
                    "description": "Which of the following cannot be used as a key in a Python dictionary?",
                    "options": ["list", "tuple", "string", "integer"],
                    "answer": "list"
                },
                {
                    "title": "Python id() function",
                    "description": "What does the built-in id() function return in Python?",
                    "options": ["The memory address of the object", "The type of the object", "The value of the object", "The name of the object"],
                    "answer": "The memory address of the object"
                },
                {
                    "title": "Python decorators placement",
                    "description": "Which symbol is used to apply a decorator to a function in Python?",
                    "options": ["@", "#", "$", "&"],
                    "answer": "@"
                },
                {
                    "title": "Python ternary operator",
                    "description": "What is the correct syntax for a ternary conditional expression in Python?",
                    "options": ["x if condition else y", "condition ? x : y", "if condition x else y", "x if condition : y"],
                    "answer": "x if condition else y"
                },
                {
                    "title": "Python map function",
                    "description": "What does the map() function return in Python 3?",
                    "options": ["An iterator", "A list", "A dictionary", "A tuple"],
                    "answer": "An iterator"
                },
                {
                    "title": "Python package import",
                    "description": "Which file is required to make a directory be treated as a Python package?",
                    "options": ["__init__.py", "package.py", "main.py", "__main__.py"],
                    "answer": "__init__.py"
                },
                {
                    "title": "Python zip function",
                    "description": "What does the zip() function do in Python?",
                    "options": ["Aggregates elements from iterables into tuples", "Compresses a file", "Extracts a zip file", "Combines strings"],
                    "answer": "Aggregates elements from iterables into tuples"
                },
                {
                    "title": "Python is vs ==",
                    "description": "What does the 'is' keyword compare in Python?",
                    "options": ["Object identity (memory address)", "Object value equality", "Object type", "Object length"],
                    "answer": "Object identity (memory address)"
                },
                {
                    "title": "Python memory allocation",
                    "description": "Where are local variables stored in Python?",
                    "options": ["Stack", "Heap", "Global memory", "Disk cache"],
                    "answer": "Stack"
                }
            ],
            "Django": [
                {
                    "title": "Django settings location",
                    "description": "Which file contains the global configuration settings of a Django project?",
                    "options": ["settings.py", "urls.py", "wsgi.py", "models.py"],
                    "answer": "settings.py"
                },
                {
                    "title": "Django template tag",
                    "description": "Which template tag is used to print variables in Django templates?",
                    "options": ["{{ variable }}", "{% variable %}", "{# variable #}", "[[ variable ]]"],
                    "answer": "{{ variable }}"
                },
                {
                    "title": "Django command runserver",
                    "description": "Which manage.py command starts the development server?",
                    "options": ["runserver", "startserver", "up", "start"],
                    "answer": "runserver"
                },
                {
                    "title": "Django URL patterns",
                    "description": "What function is used to define URL patterns in Django?",
                    "options": ["path()", "url()", "route()", "link()"],
                    "answer": "path()"
                },
                {
                    "title": "Django bulk_create",
                    "description": "Which Django QuerySet method inserts multiple rows efficiently in a single query?",
                    "options": ["bulk_create()", "insert_many()", "create_all()", "save_batch()"],
                    "answer": "bulk_create()"
                },
                {
                    "title": "Django request user",
                    "description": "How do you access the logged-in user inside a Django view function?",
                    "options": ["request.user", "request.session.user", "user", "self.user"],
                    "answer": "request.user"
                },
                {
                    "title": "Django select_related vs prefetch_related",
                    "description": "What kind of database relationship is select_related() optimized for?",
                    "options": ["One-to-many / ForeignKey", "Many-to-many", "Many-to-one backward", "No relationship"],
                    "answer": "One-to-many / ForeignKey"
                },
                {
                    "title": "Django custom template filter",
                    "description": "What decorator is used to register a custom filter in Django templates?",
                    "options": ["@register.filter", "@register.tag", "@filter", "@template_filter"],
                    "answer": "@register.filter"
                }
            ],
            "React": [
                {
                    "title": "React key prop",
                    "description": "Why is a key prop required when rendering lists in React?",
                    "options": ["To help React identify which items have changed, been added, or removed", "To style the list elements", "To bind event handlers", "To validate props"],
                    "answer": "To help React identify which items have changed, been added, or removed"
                },
                {
                    "title": "React hook rules",
                    "description": "Which of the following is a rule of React Hooks?",
                    "options": ["Only call hooks at the top level", "Call hooks inside loops", "Call hooks inside nested functions", "Call hooks from regular JS functions"],
                    "answer": "Only call hooks at the top level"
                },
                {
                    "title": "React Fragment",
                    "description": "What does a React Fragment (<>...</>) accomplish?",
                    "options": ["It groups a list of children without adding extra nodes to the DOM", "It creates a modal overlay", "It registers global styles", "It implements conditional rendering"],
                    "answer": "It groups a list of children without adding extra nodes to the DOM"
                },
                {
                    "title": "React useMemo hook",
                    "description": "What is the primary purpose of the useMemo hook in React?",
                    "options": ["To memoize expensive computations", "To cache API network responses", "To store local state", "To reference a DOM element"],
                    "answer": "To memoize expensive computations"
                },
                {
                    "title": "React useRef hook",
                    "description": "Which hook is used to access a DOM element directly in React?",
                    "options": ["useRef", "useState", "useEffect", "useMemo"],
                    "answer": "useRef"
                },
                {
                    "title": "React pure component",
                    "description": "What is a Pure Component in React?",
                    "options": ["A component that renders the same output for the same state and props", "A component without state", "A class component", "A component that renders only text"],
                    "answer": "A component that renders the same output for the same state and props"
                },
                {
                    "title": "React strict mode",
                    "description": "What does React StrictMode do in development?",
                    "options": ["It highlights potential problems in an application", "It enforces styling rules", "It minifies production code", "It blocks network requests"],
                    "answer": "It highlights potential problems in an application"
                },
                {
                    "title": "React synthetic events",
                    "description": "What is a Synthetic Event in React?",
                    "options": ["React's cross-browser wrapper around the browser's native event", "An artificial event triggered by tests", "A stylesheet loader", "A mock API request helper"],
                    "answer": "React's cross-browser wrapper around the browser's native event"
                }
            ],
            "JavaScript": [
                {
                    "title": "JS type of null",
                    "description": "What does `typeof null` return in JavaScript?",
                    "options": ["\"object\"", "\"null\"", "\"undefined\"", "\"boolean\""],
                    "answer": "\"object\""
                },
                {
                    "title": "JS strict equality",
                    "description": "What is the difference between `==` and `===` in JavaScript?",
                    "options": ["`===` compares both value and type; `==` performs type coercion", "`==` is strict; `===` is loose", "`===` only works for objects", "They are identical"],
                    "answer": "`===` compares both value and type; `==` performs type coercion"
                },
                {
                    "title": "JS bind function",
                    "description": "What does the `bind()` method do in JavaScript?",
                    "options": ["Creates a new function with a pre-set 'this' context", "Invokes a function immediately", "Converts a string to JSON", "Adds event listeners"],
                    "answer": "Creates a new function with a pre-set 'this' context"
                },
                {
                    "title": "JS NaN comparison",
                    "description": "What is the output of `NaN === NaN` in JavaScript?",
                    "options": ["false", "true", "undefined", "TypeError"],
                    "answer": "false"
                },
                {
                    "title": "JS const declaration",
                    "description": "Can you modify the properties of an object declared with `const` in JavaScript?",
                    "options": ["Yes, properties can be changed; only re-assignment of the variable is blocked", "No, the object is completely immutable", "Yes, but only in strict mode", "No, unless you use var"],
                    "answer": "Yes, properties can be changed; only re-assignment of the variable is blocked"
                },
                {
                    "title": "JS strict mode flag",
                    "description": "What string literal is used to trigger strict mode in a JavaScript file?",
                    "options": ["\"use strict\"", "\"strict\"", "\"enable strict\"", "\"strict mode\""],
                    "answer": "\"use strict\""
                },
                {
                    "title": "JS spread operator",
                    "description": "Which syntax represents the spread operator in JavaScript?",
                    "options": ["...", "..", "*", "spread"],
                    "answer": "..."
                },
                {
                    "title": "JS event bubbling",
                    "description": "What is event bubbling in JavaScript?",
                    "options": ["Event starts from the target element and propagates upwards through ancestors", "Event propagates downwards from root to target", "Event is broadcast to all components", "Event executes asynchronously in the background"],
                    "answer": "Event starts from the target element and propagates upwards through ancestors"
                },
                {
                    "title": "JS template literals",
                    "description": "Which character is used to enclose JavaScript template literals?",
                    "options": ["Backtick (`)", "Single quote (')", "Double quote (\")", "Slash (/)"],
                    "answer": "Backtick (`)"
                }
            ],
            "SQL": [
                {
                    "title": "SQL SELECT DISTINCT",
                    "description": "Which keyword is used in a SELECT statement to return only unique values?",
                    "options": ["DISTINCT", "UNIQUE", "DIFFERENT", "SINGLE"],
                    "answer": "DISTINCT"
                },
                {
                    "title": "SQL WHERE LIKE",
                    "description": "Which wildcard character represents zero or more characters in a LIKE clause?",
                    "options": ["%", "_", "*", "?"],
                    "answer": "%"
                },
                {
                    "title": "SQL Foreign Key",
                    "description": "What is a Foreign Key constraint in SQL?",
                    "options": ["A key used to link two tables together", "A key that must be unique", "A key that cannot be NULL", "A key that links to external database servers"],
                    "answer": "A key used to link two tables together"
                },
                {
                    "title": "SQL ORDER BY default",
                    "description": "What is the default sorting order for the ORDER BY clause?",
                    "options": ["Ascending (ASC)", "Descending (DESC)", "Random", "Numerical only"],
                    "answer": "Ascending (ASC)"
                },
                {
                    "title": "SQL COUNT function",
                    "description": "Which function counts all non-null values in a column?",
                    "options": ["COUNT()", "SUM()", "TOTAL()", "ADD()"],
                    "answer": "COUNT()"
                },
                {
                    "title": "SQL Aggregate GROUP BY",
                    "description": "Which clause is used in collaboration with aggregate functions to group the result-set?",
                    "options": ["GROUP BY", "ORDER BY", "HAVING", "PARTITION BY"],
                    "answer": "GROUP BY"
                },
                {
                    "title": "SQL DELETE vs TRUNCATE",
                    "description": "Which of the following is true about TRUNCATE in SQL?",
                    "options": ["It is a DDL operation and cannot be rolled back in some systems", "It is slower than DELETE", "It allows a WHERE clause", "It deletes individual rows based on locks"],
                    "answer": "It is a DDL operation and cannot be rolled back in some systems"
                },
                {
                    "title": "SQL UNION vs UNION ALL",
                    "description": "What is the difference between UNION and UNION ALL?",
                    "options": ["UNION removes duplicate rows; UNION ALL keeps all rows", "UNION keeps duplicates; UNION ALL removes them", "UNION ALL is slower", "There is no difference"],
                    "answer": "UNION removes duplicate rows; UNION ALL keeps all rows"
                },
                {
                    "title": "SQL Primary Key limit",
                    "description": "How many Primary Keys can a database table contain?",
                    "options": ["Exactly one", "Up to two", "Any number", "Zero"],
                    "answer": "Exactly one"
                }
            ],
            "HTML": [
                {
                    "title": "HTML character encoding",
                    "description": "Which tag defines the character encoding for the HTML document?",
                    "options": ["<meta charset=\"UTF-8\">", "<meta encoding=\"UTF-8\">", "<charset>UTF-8</charset>", "<html lang=\"en\">"],
                    "answer": "<meta charset=\"UTF-8\">"
                },
                {
                    "title": "HTML title location",
                    "description": "Where should the `<title>` tag be placed inside an HTML document?",
                    "options": ["Inside the <head> element", "Inside the <body> element", "Directly under <html>", "Inside <header>"],
                    "answer": "Inside the <head> element"
                },
                {
                    "title": "HTML list elements",
                    "description": "Which tag represents an unordered bulleted list in HTML?",
                    "options": ["<ul>", "<ol>", "<li>", "<list>"],
                    "answer": "<ul>"
                },
                {
                    "title": "HTML input placeholder",
                    "description": "Which attribute displays a light descriptive hint inside an empty input field?",
                    "options": ["placeholder", "value", "hint", "title"],
                    "answer": "placeholder"
                },
                {
                    "title": "HTML line break",
                    "description": "Which tag is used to insert a line break in HTML?",
                    "options": ["<br>", "<lb>", "<break>", "<newline>"],
                    "answer": "<br>"
                },
                {
                    "title": "HTML blockquote",
                    "description": "Which tag is designed to mark up a section that is quoted from another source?",
                    "options": ["<blockquote>", "<quote>", "<q>", "<cite>"],
                    "answer": "<blockquote>"
                },
                {
                    "title": "HTML forms action",
                    "description": "Which attribute specifies where to send the form data on submission?",
                    "options": ["action", "method", "target", "post"],
                    "answer": "action"
                }
            ],
            "CSS": [
                {
                    "title": "CSS position absolute",
                    "description": "An element with position absolute is positioned relative to what parent?",
                    "options": ["The nearest positioned ancestor", "The browser window", "The direct parent container", "The root html tag"],
                    "answer": "The nearest positioned ancestor"
                },
                {
                    "title": "CSS class selector",
                    "description": "What character is used to select elements with a specific class name in CSS?",
                    "options": ["Period (.)", "Hash (#)", "Asterisk (*)", "At (@)"],
                    "answer": "Period (.)"
                },
                {
                    "title": "CSS inline style priority",
                    "description": "Which styling rule takes precedence over external stylesheet rules?",
                    "options": ["Inline style attributes", "Class selector rules", "Element selector rules", "Hover state rules"],
                    "answer": "Inline style attributes"
                },
                {
                    "title": "CSS opacity invisible",
                    "description": "Which rule makes an element transparent but maintains its space in the layout?",
                    "options": ["opacity: 0", "display: none", "visibility: hidden", "color: transparent"],
                    "answer": "opacity: 0"
                },
                {
                    "title": "CSS font weight bold",
                    "description": "Which property specifies the boldness of text in CSS?",
                    "options": ["font-weight", "font-style", "text-bold", "font-bold"],
                    "answer": "font-weight"
                },
                {
                    "title": "CSS overflow hidden",
                    "description": "What happens to content that overflows a container with `overflow: hidden`?",
                    "options": ["It is clipped and invisible", "It displays scrollbars", "It expands the container", "It wraps to the next line"],
                    "answer": "It is clipped and invisible"
                },
                {
                    "title": "CSS units rem",
                    "description": "What does the `rem` unit scale relative to in CSS?",
                    "options": ["The font-size of the root element (html)", "The font-size of the parent element", "The viewport width", "The browser window height"],
                    "answer": "The font-size of the root element (html)"
                }
            ],
            "Data Structures": [
                {
                    "title": "DS Queue FIFO",
                    "description": "Which principle does a Queue data structure operate on?",
                    "options": ["FIFO (First In First Out)", "LIFO (Last In First Out)", "Random Access", "Priority selection"],
                    "answer": "FIFO (First In First Out)"
                },
                {
                    "title": "DS Linked List node",
                    "description": "What are the two basic components of a singly linked list node?",
                    "options": ["Data value and a pointer to the next node", "Data value and a pointer to the previous node", "Index number and value", "Left child pointer and right child pointer"],
                    "answer": "Data value and a pointer to the next node"
                },
                {
                    "title": "DS Stack LIFO",
                    "description": "Which data structure operates on the LIFO principle?",
                    "options": ["Stack", "Queue", "Binary Tree", "Graph"],
                    "answer": "Stack"
                },
                {
                    "title": "DS Binary Search Tree rule",
                    "description": "In a Binary Search Tree (BST), what is true about the left child of a node?",
                    "options": ["Its value is less than the node's value", "Its value is greater than the node's value", "Its value is equal to the right child", "It must have a prime value"],
                    "answer": "Its value is less than the node's value"
                },
                {
                    "title": "DS Hash Collision",
                    "description": "What is a hash collision?",
                    "options": ["When two different keys produce the same hash index value", "When a hash table runs out of memory", "When a key is deleted", "When a query is cached"],
                    "answer": "When two different keys produce the same hash index value"
                },
                {
                    "title": "DS Graph representations",
                    "description": "Which of the following is a standard way to represent a graph in memory?",
                    "options": ["Adjacency matrix", "Linked list stack", "Binary search tree", "Hash code value"],
                    "answer": "Adjacency matrix"
                },
                {
                    "title": "DS Deque",
                    "description": "What is a Double-ended Queue (Deque)?",
                    "options": ["A queue where insertions and deletions can occur at both ends", "A queue with double priority", "A stack that holds queues", "A cache system"],
                    "answer": "A queue where insertions and deletions can occur at both ends"
                },
                {
                    "title": "DS Heap property",
                    "description": "In a Max-Heap, what is true about the root element?",
                    "options": ["It holds the maximum element of the heap", "It holds the minimum element", "It has exactly one child", "It must be an even integer"],
                    "answer": "It holds the maximum element of the heap"
                }
            ],
            "Algorithms": [
                {
                    "title": "Binary Search pre-requisite",
                    "description": "What is a required pre-condition for executing a Binary Search on an array?",
                    "options": ["The array elements must be sorted", "The array must be empty", "The array must contain only integers", "The array size must be a power of two"],
                    "answer": "The array elements must be sorted"
                },
                {
                    "title": "Bubble Sort complexity",
                    "description": "What is the worst-case time complexity of Bubble Sort?",
                    "options": ["O(n^2)", "O(n log n)", "O(n)", "O(1)"],
                    "answer": "O(n^2)"
                },
                {
                    "title": "Recursion base case",
                    "description": "What is the role of a base case in a recursive algorithm?",
                    "options": ["To terminate the recursion and prevent infinite loops", "To initialize variables", "To log execution time", "To double execution speed"],
                    "answer": "To terminate the recursion and prevent infinite loops"
                },
                {
                    "title": "Dijkstra algorithm",
                    "description": "What is Dijkstra's algorithm used for?",
                    "options": ["Finding the shortest path in a graph from a single source node", "Sorting a list of integers", "Compressing a binary tree", "Validating balanced trees"],
                    "answer": "Finding the shortest path in a graph from a single source node"
                },
                {
                    "title": "Dynamic Programming",
                    "description": "What is a core concept in Dynamic Programming?",
                    "options": ["Solving sub-problems and storing their results (Memoization)", "Sorting elements using recursion", "Hashing inputs variables", "Searching files in folders"],
                    "answer": "Solving sub-problems and storing their results (Memoization)"
                },
                {
                    "title": "Merge Sort complexity",
                    "description": "What is the time complexity of Merge Sort in all cases (best, average, worst)?",
                    "options": ["O(n log n)", "O(n^2)", "O(n)", "O(log n)"],
                    "answer": "O(n log n)"
                },
                {
                    "title": "Quick Sort Pivot",
                    "description": "What is the main operation in a Quick Sort algorithm?",
                    "options": ["Partitioning elements around a pivot value", "Merging sorted lists", "Splitting values in half", "Inverting trees"],
                    "answer": "Partitioning elements around a pivot value"
                },
                {
                    "title": "Greedy Algorithms",
                    "description": "What defines a Greedy Algorithm?",
                    "options": ["Making locally optimal choices at each stage in hopes of finding global optimum", "Solving all possible options recursively", "Caching all calculated database queries", "Sorting values in reverse order"],
                    "answer": "Making locally optimal choices at each stage in hopes of finding global optimum"
                }
            ],
            "Aptitude": [
                {
                    "title": "Speed Distance Time",
                    "description": "A train covers a distance of 360 km in 4 hours. What is its speed in meters per second?",
                    "options": ["25 m/s", "90 m/s", "20 m/s", "15 m/s"],
                    "answer": "25 m/s"
                },
                {
                    "title": "Work and Time",
                    "description": "If A can complete a project in 10 days and B in 15 days, how many days will they take working together?",
                    "options": ["6 days", "5 days", "7.5 days", "12 days"],
                    "answer": "6 days"
                },
                {
                    "title": "Simple Interest",
                    "description": "Find the simple interest on $2000 at 5% per annum for 3 years.",
                    "options": ["$300", "$150", "$100", "$400"],
                    "answer": "$300"
                },
                {
                    "title": "Percentage calculation",
                    "description": "What is 15% of 200?",
                    "options": ["30", "15", "20", "25"],
                    "answer": "30"
                },
                {
                    "title": "Ratio Proportion",
                    "description": "If a:b = 2:3 and b:c = 4:5, find the ratio a:b:c.",
                    "options": ["8:12:15", "2:4:5", "8:6:15", "2:3:5"],
                    "answer": "8:12:15"
                }
            ],
            "Reasoning": [
                {
                    "title": "Number Series",
                    "description": "Find the next number in the sequence: 2, 4, 8, 16, 32, ...",
                    "options": ["64", "48", "40", "128"],
                    "answer": "64"
                },
                {
                    "title": "Letter Coding",
                    "description": "If CODE is written as DPEF, how is BOOK written in that code?",
                    "options": ["CPPL", "CNNL", "AQNJ", "CPPM"],
                    "answer": "CPPL"
                },
                {
                    "title": "Blood Relations",
                    "description": "Pointing to a photograph, a man says, 'He is the son of my father's only son.' Who is the man in the photo?",
                    "options": ["His son", "His father", "His brother", "His nephew"],
                    "answer": "His son"
                },
                {
                    "title": "Direction Sense",
                    "description": "A man walks 3 km North, then turns East and walks 4 km. How far is he from his starting point?",
                    "options": ["5 km", "7 km", "1 km", "12 km"],
                    "answer": "5 km"
                },
                {
                    "title": "Syllogism",
                    "description": "Statement: All cats are dogs. All dogs are mammals. Conclusion: Are all cats mammals?",
                    "options": ["Yes, definitely", "No, never", "Cannot be determined", "Only some cats are mammals"],
                    "answer": "Yes, definitely"
                }
            ],
            "English": [
                {
                    "title": "Synonym selection",
                    "description": "What is the synonym of the word 'ABUNDANT'?",
                    "options": ["Plentiful", "Scarce", "Rare", "Lacking"],
                    "answer": "Plentiful"
                },
                {
                    "title": "Antonym selection",
                    "description": "What is the antonym of the word 'AMATEUR'?",
                    "options": ["Professional", "Beginner", "Novice", "Learner"],
                    "answer": "Professional"
                },
                {
                    "title": "Fill in the blank preposition",
                    "description": "She is interested _____ learning new foreign languages.",
                    "options": ["in", "on", "at", "for"],
                    "answer": "in"
                },
                {
                    "title": "Active Passive voice",
                    "description": "Change to passive voice: 'The chef prepared a delicious meal.'",
                    "options": ["A delicious meal was prepared by the chef.", "A delicious meal is prepared by the chef.", "The chef has prepared a delicious meal.", "A delicious meal prepared the chef."],
                    "answer": "A delicious meal was prepared by the chef."
                },
                {
                    "title": "Spelling check",
                    "description": "Which of the following is the correct spelling?",
                    "options": ["Accommodation", "Acomodation", "Accomodation", "Acommodation"],
                    "answer": "Accommodation"
                }
            ]
        }

        # Seed additional questions
        questions_to_create = []
        for topic, questions in mcq_data.items():
            current_count = Question.objects.filter(topic=topic, question_type='multiple_choice').count()
            needed = 20 - current_count
            
            if needed <= 0:
                self.stdout.write(f"Topic '{topic}' already has {current_count} MCQs.")
                continue
                
            self.stdout.write(f"Topic '{topic}': current MCQs count is {current_count}. Adding {needed} MCQs...")
            
            # Select up to `needed` questions from our pre-defined dataset
            to_add = questions[:needed]
            for q in to_add:
                questions_to_create.append(Question(
                    title=q["title"],
                    topic=topic,
                    difficulty="Medium",
                    question_type="multiple_choice",
                    description=q["description"],
                    test_cases=q["options"],
                    answer=q["answer"]
                ))
                
        if questions_to_create:
            Question.objects.bulk_create(questions_to_create)
            self.stdout.write(self.style.SUCCESS(f"Successfully seeded {len(questions_to_create)} additional MCQs!"))
        else:
            self.stdout.write("No additional MCQs needed to be seeded.")
