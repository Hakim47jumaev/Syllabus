from django.shortcuts import render


def python_syllabus(request):
    syllabus = {
        "title": "Python",
        "icon": "🐍",
        "color": "#3776AB",
        "accent": "#FFD43B",
        "description": "Full-stack Python developer program — from fundamentals to deployment.",
        "courses": [
            {
                "id": "python3",
                "title": "Python 3",
                "color": "#3776AB",
                "duration": "4 Weeks",
                "format": "6 days/week, ~2 hours/day",
                "weeks": [
                    {
                        "number": 1,
                        "title": "Introduction",
                        "days": [
                            {
                                "day": 1,
                                "title": "Setting up, Variables, Expressions and Statements",
                                "topics": [
                                    "Introduction to Python",
                                    "Popular websites in Python/Django",
                                    "Why Python",
                                    "Installing Python (Mac and Windows)",
                                    "Visual Studio Code (extensions)",
                                    "Variables",
                                    "Expressions",
                                    "Statements",
                                    "Type conversions",
                                    "Doc strings",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Conditions, Match Case, Handling Errors and Exceptions",
                                "topics": [
                                    "Conditional Expression",
                                    "if, elif, else",
                                    "Match Case",
                                    "Try … except … finally",
                                    "Except and handling",
                                    "While loops",
                                    "Break, continue and pass",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "For Loop, Range, List and Tuple",
                                "topics": [
                                    "Range",
                                    "For loop",
                                    "Mutable vs immutable",
                                    "Lists",
                                    "List vs arrays",
                                    "List comprehension",
                                    "Tuples",
                                    "Tuple vs lists",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "String and Dict",
                                "topics": [
                                    "Working with strings",
                                    "Basic string methods",
                                    "Formatting",
                                    "Dictionary",
                                    "Dict comprehension",
                                    "Practice",
                                ],
                            },
                            {
                                "day": 5,
                                "title": "Set and Practice",
                                "topics": [
                                    "Sets",
                                    "Basic set methods",
                                    "Practice",
                                ],
                            },
                            {"day": 6, "title": "Exam 1", "topics": []},
                        ],
                    },
                    {
                        "number": 2,
                        "title": "Strong Foundation",
                        "days": [
                            {
                                "day": 1,
                                "title": "Functions",
                                "topics": [
                                    "Functions",
                                    "Function parameters",
                                    "Return statement",
                                    "Packing and unpacking parameters",
                                    "Passing parameters by reference and value",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Recursive and Page Layout",
                                "topics": [
                                    "Recursive function",
                                    "Application layout",
                                    "Modules",
                                    "Import statement",
                                    "dir() function",
                                    "Packages",
                                    "Collections module",
                                    "Variable scope",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Nested Functions and Closure",
                                "topics": [
                                    "Nested functions",
                                    "Closure",
                                    "Practice",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "Decorator and Anonymous Function",
                                "topics": [
                                    "Introduction to decorators",
                                    "Function decorators",
                                    "Anonymous functions / lambda expressions",
                                ],
                            },
                            {
                                "day": 5,
                                "title": "Modules",
                                "topics": [
                                    "Math module",
                                    "Date-time module",
                                    "Random module",
                                    "Decimal module",
                                ],
                            },
                            {"day": 6, "title": "Exam 2", "topics": []},
                        ],
                    },
                    {
                        "number": 3,
                        "title": "OOP",
                        "days": [
                            {
                                "day": 1,
                                "title": "OOP",
                                "topics": [
                                    "What is OOP",
                                    "Why OOP",
                                    "Classes and Objects",
                                    "Constructor and destructor",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Attributes and Methods",
                                "topics": [
                                    "Attributes and methods",
                                    "Static, instance and class method",
                                    "String representation (__repr__(), __str__())",
                                    "Magic methods",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "OOP Encapsulation",
                                "topics": [
                                    "Access modifiers",
                                    "Encapsulation",
                                    "Getter and setter",
                                    "Properties",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "OOP Inheritance",
                                "topics": [
                                    "Inheritance",
                                    "Multiple Inheritance",
                                    "Mixins",
                                    "super()",
                                    "Enums",
                                ],
                            },
                            {
                                "day": 5,
                                "title": "OOP Polymorphism and Abstraction",
                                "topics": [
                                    "Overloading and overriding",
                                    "Polymorphism",
                                    "Abstract classes",
                                    "Abstract methods",
                                    "Practice",
                                ],
                            },
                            {"day": 6, "title": "Exam 3", "topics": []},
                        ],
                    },
                    {
                        "number": 4,
                        "title": "Working with Files and Asynchronous",
                        "days": [
                            {
                                "day": 1,
                                "title": "Iterator and Generator",
                                "topics": [
                                    "Iterator",
                                    "Iterable objects",
                                    "Generator",
                                    "Practice",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "File System Operations",
                                "topics": [
                                    "Creating files and directories",
                                    "Iterating over directory contents",
                                    "Searching for files and folders using wildcards",
                                    "Moving and deleting files and folders",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "File Input and Output",
                                "topics": [
                                    "Opening and closing files",
                                    "Text files",
                                    "Working with CSV files",
                                    "Module OS",
                                    "Word counting program",
                                    "Working with PDF",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "Concurrency in Python",
                                "topics": [
                                    "Multiprocessing, Multithreading, Asynchronous",
                                    "Writing async functions",
                                ],
                            },
                            {"day": 5, "title": "Practice", "topics": []},
                            {"day": 6, "title": "Exam 4", "topics": []},
                        ],
                    },
                ],
            },
            {
                "id": "postgresql",
                "title": "PostgreSQL",
                "color": "#336791",
                "duration": "2 Weeks",
                "format": "6 days/week, ~2 hours/day",
                "weeks": [
                    {
                        "number": 1,
                        "title": "Fundamentals",
                        "days": [
                            {
                                "day": 1,
                                "title": "Database",
                                "topics": [
                                    "Installing the PostgreSQL server",
                                    "What is a Database (relational and non-relational)",
                                    "What is RDBMS",
                                    "What is PostgreSQL?",
                                    "Using pgAdmin — a graphical client",
                                    "Running SQL queries in pgAdmin",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Operations with Data",
                                "topics": [
                                    "Creating and deleting databases",
                                    "Creating and dropping tables",
                                    "Updating table data",
                                    "Altering table columns",
                                    "Understanding PostgreSQL data types",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Relations",
                                "topics": [
                                    "Relations between tables (foreign key constraint)",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "Requests (Part 1)",
                                "topics": [
                                    "Receiving data — SELECT command",
                                    "Filtration — WHERE",
                                    "DISTINCT — Fetching unique values",
                                    "ORDER BY — Sorting",
                                    "LIMIT and OFFSET — Getting a range of rows",
                                    "Filter operators (IN, BETWEEN)",
                                    "Aggregate functions",
                                ],
                            },
                            {
                                "day": 5,
                                "title": "Requests (Part 2)",
                                "topics": [
                                    "Grouping",
                                    "Subqueries",
                                ],
                            },
                            {"day": 6, "title": "Exam 1", "topics": []},
                        ],
                    },
                    {
                        "number": 2,
                        "title": "Joins and Advanced",
                        "days": [
                            {
                                "day": 1,
                                "title": "Joining Tables",
                                "topics": [
                                    "Implicit table join",
                                    "INNER JOIN",
                                    "OUTER JOIN",
                                    "Join with grouping",
                                    "Union of sets — UNION",
                                    "Difference of sets — EXCEPT",
                                    "Intersection — INTERSECT",
                                ],
                            },
                            {"day": 2, "title": "Practice", "topics": []},
                            {
                                "day": 3,
                                "title": "Extra Materials",
                                "topics": [
                                    "Postgres Backup and restore database",
                                    "Indexing",
                                    "SQL Stored Procedures",
                                ],
                            },
                            {"day": 4, "title": "Practice", "topics": []},
                            {"day": 5, "title": "Practice", "topics": []},
                            {"day": 6, "title": "Exam 2", "topics": []},
                        ],
                    },
                ],
            },
            {
                "id": "python-postgres",
                "title": "Python + Postgres",
                "color": "#2ECC71",
                "duration": "2 Weeks",
                "format": "6 days/week, ~2 hours/day",
                "weeks": [
                    {
                        "number": 3,
                        "title": "Telegram Bot Basics",
                        "days": [
                            {
                                "day": 1,
                                "title": "Connect Python to PostgreSQL",
                                "topics": [
                                    "DB connection (connection string)",
                                    "Open and close DB",
                                    "Execute and commit",
                                    "Fetching data",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Working with Telegram Bot (Part 1)",
                                "topics": [
                                    "What is Aiogram",
                                    "Registering and configuring a bot",
                                    "Handling /start, messages",
                                    "Working asynchronously with Telegram API",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Working with Telegram Bot (Part 2)",
                                "topics": [
                                    "Reply keyboard buttons",
                                    "Connect with database",
                                    "Use Telegram bot services",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "Working with Telegram Bot (Part 3)",
                                "topics": [
                                    "Filters (F, Lambda)",
                                    "Broadcast",
                                ],
                            },
                            {
                                "day": 5,
                                "title": "Practice",
                                "topics": [
                                    "Work with Git",
                                    "Environment variables",
                                ],
                            },
                            {"day": 6, "title": "Exam", "topics": []},
                        ],
                    },
                    {
                        "number": 4,
                        "title": "Telegram Bot + SQLAlchemy (ORM)",
                        "days": [
                            {
                                "day": 1,
                                "title": "Advanced Telegram Bot",
                                "topics": [
                                    "Inline buttons",
                                    "Callback queries",
                                    "State",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Routers and Media",
                                "topics": [
                                    "Routers",
                                    "Sending and saving media",
                                    "Practice",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "SQLAlchemy (Part 1)",
                                "topics": [
                                    "What is ORM",
                                    "Installing SQLAlchemy",
                                    "SQLAlchemy Core vs ORM",
                                    "Defining Models and connecting with bot",
                                    "CRUD Operations using SQLAlchemy ORM",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "SQLAlchemy (Part 2)",
                                "topics": [
                                    "Creating Relationships",
                                    "Sessions and Queries",
                                    "Practice",
                                ],
                            },
                            {"day": 5, "title": "Practice", "topics": []},
                            {"day": 6, "title": "Exam", "topics": []},
                        ],
                    },
                ],
            },
            {
                "id": "django",
                "title": "Django MVT",
                "color": "#092E20",
                "duration": "4 Weeks",
                "format": "6 days/week, ~2 hours/day",
                "weeks": [
                    {
                        "number": 1,
                        "title": "Django MVT",
                        "days": [
                            {
                                "day": 1,
                                "title": "Introduction to Django",
                                "topics": [
                                    "What is Django",
                                    "MVT vs MVC architecture",
                                    "Installing and configuring Django",
                                    "Create first project using Django",
                                    "Difference between app and project",
                                    "Processing request",
                                    "HttpRequest and HttpResponse",
                                    "View Options",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Templates",
                                "topics": [
                                    "Creating and using templates",
                                    "Passing data to templates",
                                    "Built-in template tags and template filters",
                                    "Configure static and media files",
                                    "Template View",
                                    "Template Configuration",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Models",
                                "topics": [
                                    "Creating Models",
                                    "Relations",
                                    "Migrations",
                                    "Show data from models in templates",
                                    "CRUD Operation with admin panel",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "CRUD Operation with FBV",
                                "topics": [
                                    "Create function",
                                    "View function",
                                    "Update function",
                                    "Delete function",
                                ],
                            },
                            {"day": 5, "title": "Practice", "topics": []},
                            {"day": 6, "title": "Exam 1", "topics": []},
                        ],
                    },
                    {
                        "number": 2,
                        "title": "Querysets and Authentication",
                        "days": [
                            {
                                "day": 1,
                                "title": "Filter and Search",
                                "topics": [
                                    "Django ORM Querysets",
                                    "Filtering (all, get, filter, exclude, lookup fields)",
                                    "Search",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Advanced Querysets",
                                "topics": [
                                    "Reverse relation",
                                    "select_related and prefetch_related (Join queries)",
                                    "Aggregate and annotate",
                                    "Practice",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Authentication with Session",
                                "topics": [
                                    "Register",
                                    "Login",
                                    "Logout",
                                    "Practice",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "Email Confirmation",
                                "topics": [
                                    "Register with email confirmation",
                                    "Reset password",
                                    "Change password",
                                    "Practice",
                                ],
                            },
                            {"day": 5, "title": "Practice", "topics": []},
                            {"day": 6, "title": "Exam 2", "topics": []},
                        ],
                    },
                    {
                        "number": 3,
                        "title": "Authorization",
                        "days": [
                            {
                                "day": 1,
                                "title": "Permissions",
                                "topics": [
                                    "Built-in Django permissions",
                                    "Customizing permissions for CBV and FBV",
                                    "Role-based access control (RBAC)",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Customizing User Authentication",
                                "topics": [
                                    "Extending Django's User model (AbstractBaseUser and AbstractUser)",
                                    "Custom login flows and validation",
                                    "Practice",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Work with Forms",
                                "topics": [
                                    "Submitting forms",
                                    "Defining Django forms",
                                    "Form field types",
                                    "Setting up the form and its fields",
                                    "Data Validation",
                                    "Styling form fields",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "CRUD with CBV",
                                "topics": [
                                    "CRUD with CBV",
                                    "Customize Django admin",
                                    "Practice",
                                ],
                            },
                            {"day": 5, "title": "Practice", "topics": []},
                            {"day": 6, "title": "Exam 3 (Project)", "topics": []},
                        ],
                    },
                    {
                        "number": 4,
                        "title": "Clean Architecture in Django",
                        "days": [
                            {
                                "day": 1,
                                "title": "Save Method in Models",
                                "topics": [
                                    "Save method in models",
                                    "Hard delete and soft delete",
                                    "Practice",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Signals",
                                "topics": [
                                    "What is Django signals",
                                    "When we use it",
                                    "pre_save, post_save, pre_delete, post_delete, pre_init, etc.",
                                    "Practice",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Middlewares",
                                "topics": [
                                    "What is Django middleware",
                                    "Built-in middleware",
                                    "Custom middlewares",
                                    "Practice",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "Deployment",
                                "topics": [
                                    "Basic Linux commands",
                                    "Deploy Django project with simple web server (runserver)",
                                    "Practice",
                                ],
                            },
                            {"day": 5, "title": "Practice", "topics": []},
                            {"day": 6, "title": "Exam 4 (Project)", "topics": []},
                        ],
                    },
                ],
            },
            {
                "id": "drf",
                "title": "Django REST Framework",
                "color": "#A30000",
                "duration": "4 Weeks",
                "format": "6 days/week, ~2 hours/day",
                "weeks": [
                    {
                        "number": 1,
                        "title": "DRF Core & Data Modeling",
                        "days": [
                            {
                                "day": 1,
                                "title": "REST & DRF Basics",
                                "topics": [
                                    "REST vs MVC",
                                    "API, JSON, HTTP methods",
                                    "HTTP status codes (200 / 201 / 400 / 401 / 403 / 404)",
                                    "DRF architecture",
                                    "FBV vs CBV",
                                    "First CRUD API",
                                    "Postman",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Serializers (Deep Dive)",
                                "topics": [
                                    "Serializer vs ModelSerializer",
                                    "Fields",
                                    "ReadOnly / WriteOnly fields",
                                    "Validation: field-level and object-level",
                                    "create() / update() methods",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Relations & Nested Serializers",
                                "topics": [
                                    "OneToOne / ForeignKey / ManyToMany relationships",
                                    "Nested serializers",
                                    "Writable nested serializers",
                                    "to_representation()",
                                    "Custom output structure",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "QuerySets & Performance",
                                "topics": [
                                    "QuerySet lifecycle",
                                    "select_related",
                                    "prefetch_related",
                                    "N+1 problem",
                                    "Filtering, Search, Ordering",
                                ],
                            },
                            {
                                "day": 5,
                                "title": "Views",
                                "topics": [
                                    "APIView",
                                    "GenericAPIView",
                                    "Mixins",
                                    "ViewSets",
                                    "Routers",
                                ],
                            },
                            {"day": 6, "title": "Mini Exam", "topics": []},
                        ],
                    },
                    {
                        "number": 2,
                        "title": "Authentication, Permissions & Business Logic",
                        "days": [
                            {
                                "day": 1,
                                "title": "Authentication",
                                "topics": [
                                    "Session authentication",
                                    "Token authentication",
                                    "JWT (SimpleJWT)",
                                    "Access and Refresh tokens",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Permissions & RBAC",
                                "topics": [
                                    "Built-in permissions",
                                    "Custom permissions",
                                    "Object-level permissions",
                                    "Role-Based Access Control (RBAC)",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Business Logic",
                                "topics": [
                                    "Fat views vs service layer",
                                    "Services",
                                    "Validators",
                                    "Reusable logic",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "Error Handling & API Documentation",
                                "topics": [
                                    "DRF exceptions",
                                    "Custom exception handler",
                                    "Proper error responses",
                                    "Swagger / OpenAPI: drf-spectacular, schemas",
                                ],
                            },
                            {
                                "day": 5,
                                "title": "Practice",
                                "topics": [
                                    "Refactoring",
                                    "Code review",
                                    "Fixing architecture mistakes",
                                ],
                            },
                            {"day": 6, "title": "Exam", "topics": []},
                        ],
                    },
                    {
                        "number": 3,
                        "title": "Advanced DRF & Async Concepts",
                        "days": [
                            {
                                "day": 1,
                                "title": "Performance",
                                "topics": [
                                    "Pagination strategies",
                                    "Throttling",
                                    "Caching overview",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Redis",
                                "topics": [
                                    "Cache backend",
                                    "Per-view caching",
                                    "Cache invalidation",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Celery (Basics)",
                                "topics": [
                                    "Background tasks",
                                    "Email / notifications",
                                    "Async jobs (conceptual overview)",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "Project Start",
                                "topics": [
                                    "Project selection: LMS / Marketplace / CRM",
                                    "Database schema design",
                                ],
                            },
                            {"day": 5, "title": "Practice — API Implementation", "topics": []},
                            {
                                "day": 6,
                                "title": "Review",
                                "topics": [
                                    "Debugging",
                                    "Optimization",
                                    "Refactoring",
                                ],
                            },
                        ],
                    },
                    {
                        "number": 4,
                        "title": "Testing, Docker & Deployment",
                        "days": [
                            {
                                "day": 1,
                                "title": "Testing",
                                "topics": [
                                    "Why tests are needed",
                                    "APITestCase",
                                    "APIClient",
                                    "Authentication tests",
                                    "CRUD endpoint tests",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Docker Basics",
                                "topics": [
                                    "Docker concepts",
                                    "Dockerfile",
                                    "Images and containers",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Docker Compose",
                                "topics": [
                                    "DRF + PostgreSQL",
                                    "Volumes",
                                    "Environment variables",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "Deployment",
                                "topics": [
                                    "Gunicorn",
                                    "WSGI",
                                    "Ubuntu server setup",
                                    "Nginx (reverse proxy)",
                                ],
                            },
                            {
                                "day": 5,
                                "title": "Practice",
                                "topics": [
                                    "Fixing deployment issues",
                                    "Logs",
                                    "Debugging in production",
                                ],
                            },
                            {"day": 6, "title": "Final Exam (Project)", "topics": []},
                        ],
                    },
                ],
            },
            {
                "id": "fastapi",
                "title": "FastAPI",
                "color": "#009688",
                "duration": "4 Weeks",
                "format": "6 days/week, ~2 hours/day",
                "weeks": [
                    {
                        "number": 1,
                        "title": "FastAPI Core & API Fundamentals",
                        "days": [
                            {
                                "day": 1,
                                "title": "FastAPI Introduction",
                                "topics": [
                                    "What is FastAPI",
                                    "FastAPI vs Django REST Framework",
                                    "ASGI basics",
                                    "Installing FastAPI",
                                    "Uvicorn",
                                    "Project structure",
                                    "Automatic Swagger & ReDoc",
                                    "First FastAPI application",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Routing & Request Handling",
                                "topics": [
                                    "Path parameters",
                                    "Query parameters",
                                    "Body parameters",
                                    "HTTP methods (GET, POST, PUT, PATCH, DELETE)",
                                    "Status codes and responses",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Pydantic Models",
                                "topics": [
                                    "Pydantic BaseModel",
                                    "Field types",
                                    "Optional fields and default values",
                                    "Validation and custom validators",
                                    "Response models",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "Error Handling & Response Design",
                                "topics": [
                                    "HTTPException",
                                    "Custom error responses",
                                    "Status codes best practices",
                                    "Consistent API response structure",
                                ],
                            },
                            {
                                "day": 5,
                                "title": "Dependency Injection",
                                "topics": [
                                    "What is dependency injection",
                                    "Depends()",
                                    "Shared dependencies",
                                    "Database session dependency (mocked)",
                                ],
                            },
                            {"day": 6, "title": "Mini Exam", "topics": []},
                        ],
                    },
                    {
                        "number": 2,
                        "title": "Database Integration & Authentication",
                        "days": [
                            {
                                "day": 1,
                                "title": "SQLAlchemy ORM (Sync)",
                                "topics": [
                                    "What is ORM",
                                    "SQLAlchemy Core vs ORM",
                                    "Engine and session",
                                    "Models",
                                    "CRUD operations",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "SQLAlchemy Relationships",
                                "topics": [
                                    "One-to-One",
                                    "One-to-Many",
                                    "Many-to-Many",
                                    "Nested responses",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Authentication",
                                "topics": [
                                    "Authentication vs Authorization",
                                    "Password hashing (passlib, bcrypt)",
                                    "JWT basics",
                                    "Access tokens",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "Authorization & RBAC",
                                "topics": [
                                    "Role-based access control",
                                    "Dependency-based permissions",
                                    "Protecting endpoints",
                                ],
                            },
                            {
                                "day": 5,
                                "title": "Practice",
                                "topics": [
                                    "Refactor endpoints",
                                    "Improve structure",
                                    "Code review",
                                ],
                            },
                            {"day": 6, "title": "Exam", "topics": []},
                        ],
                    },
                    {
                        "number": 3,
                        "title": "Async, Structure & Testing",
                        "days": [
                            {
                                "day": 1,
                                "title": "Async FastAPI",
                                "topics": [
                                    "async / await",
                                    "Async endpoints",
                                    "Async SQLAlchemy (concept + basic usage)",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Project Structure",
                                "topics": [
                                    "Routers",
                                    "Services",
                                    "Reusable logic",
                                    "Separation of concerns",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Testing",
                                "topics": [
                                    "Why API tests matter",
                                    "pytest basics",
                                    "TestClient",
                                    "Testing endpoints",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "Caching Overview",
                                "topics": [
                                    "Why caching is needed",
                                    "Redis overview",
                                    "Simple caching strategy",
                                ],
                            },
                            {
                                "day": 5,
                                "title": "Practice",
                                "topics": [
                                    "Debugging",
                                    "Optimization",
                                    "Refactoring",
                                ],
                            },
                            {
                                "day": 6,
                                "title": "Review",
                                "topics": [
                                    "Code review",
                                    "Architecture fixes",
                                ],
                            },
                        ],
                    },
                    {
                        "number": 4,
                        "title": "Docker & Deployment",
                        "days": [
                            {
                                "day": 1,
                                "title": "Docker Basics",
                                "topics": [
                                    "Containerization concepts",
                                    "Dockerfile",
                                    "Images and containers",
                                ],
                            },
                            {
                                "day": 2,
                                "title": "Docker Compose",
                                "topics": [
                                    "FastAPI + PostgreSQL",
                                    "Environment variables",
                                    "Volumes",
                                ],
                            },
                            {
                                "day": 3,
                                "title": "Production Server",
                                "topics": [
                                    "Uvicorn vs Gunicorn",
                                    "Gunicorn with Uvicorn workers",
                                    "ASGI server setup",
                                ],
                            },
                            {
                                "day": 4,
                                "title": "Nginx & Deployment",
                                "topics": [
                                    "Nginx basics",
                                    "Reverse proxy",
                                    "Deploy FastAPI on Ubuntu",
                                ],
                            },
                            {
                                "day": 5,
                                "title": "Practice",
                                "topics": [
                                    "Fix deployment issues",
                                    "Logs",
                                    "Debugging in production",
                                ],
                            },
                            {"day": 6, "title": "Final Exam (Project)", "topics": []},
                        ],
                    },
                ],
            },
        ],
    }
    return render(request, "syllabus/python.html", {"syllabus": syllabus})


def cpp_syllabus(request):
    syllabus = {
        "title": "C++",
        "subtitle": "Basics of C++",
        "icon": "⚡",
        "color": "#00599C",
        "accent": "#F34B7D",
        "duration": "1 Month",
        "format": "4 weeks, 5 lessons per week, 2 hours per lesson",
        "goal": "Teach students the fundamentals of C++, including input/output, variables, operators, conditions, loops, and arrays.",
        "description": "A complete beginner-friendly course covering the fundamentals of C++ programming in just 4 weeks.",
        "modules": [
            {
                "number": 1,
                "title": "Introduction, Output, and Basic Operations",
                "week": "Week 1",
                "topics": [
                    "About C++ — history, structure of a program",
                    "Output: cout and printing to the console",
                    "Mathematical operators: +, -, *, /, %",
                    "Variables and input: cin, variable types",
                    "Some built-in functions: max(), min(), swap(), and others",
                ],
            },
            {
                "number": 2,
                "title": "Conditional Statements",
                "week": "Week 2",
                "topics": [
                    "if condition",
                    "Comparison operators: ==, !=, >, <, >=, <=",
                    "if ... else if ... else",
                    "Logical operators: and, or",
                    "Practice: combining conditions",
                ],
            },
            {
                "number": 3,
                "title": "Loops",
                "week": "Week 3",
                "topics": [
                    "What is a loop",
                    "for loop: syntax (start, stop, step)",
                    "Infinite loops",
                    "Practice with for loops",
                    "while and do-while loops",
                ],
            },
            {
                "number": 4,
                "title": "Arrays",
                "week": "Week 4",
                "topics": [
                    "What is an array and indexes",
                    "Accessing and modifying array elements",
                    "Sorting arrays: built-in functions",
                    "Custom sorting algorithms",
                    "Practice and mini-projects",
                ],
            },
        ],
    }
    return render(request, "syllabus/cpp.html", {"syllabus": syllabus})
