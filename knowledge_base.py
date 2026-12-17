# CareerMate Phase 2 - Knowledge Base

# ----------------------------------
# 1. KNOWLEDGE FACTS
# ----------------------------------

FACTS = [
    ("knows", "Sath", "Python"),
    ("knows", "Sath", "Java"),
    ("knows", "Sath", "SQL"),
    ("knows", "Sath", "C++"),
    ("knows", "Sath", "HTML"),
    ("knows", "Sath", "CSS"),
    ("knows", "Sath", "MySQL"),
    ("knows", "Sath", "Git"),
    ("knows", "Sath", "GitHub"),
    ("knows", "Sath", "DSA"),
    ("knows", "Sath", "JDBC"),
    ("knows", "Sath", "Java Swing"),
    ("knows", "Sath", "Pandas"),
    ("knows", "Sath", "NumPy"),

    ("built", "Sath", "College Placement Tracker"),
    ("built", "Sath", "Food Order Management System"),
    ("built", "Sath", "Smart Route Optimizer"),

    ("uses", "Sath", "Dijkstra")
]


# ----------------------------------
# 2. KNOWLEDGE RULES
# ----------------------------------

RULES = [

    # R1: Software Developer Eligibility
    {
        "conditions": [
            ("knows", "?user", "Python"),
            ("knows", "?user", "Java")
        ],
        "conclusion": (
            "eligible", "?user", "Software Developer"
        )
    },

    # R2: Programming Problem Solving
    {
        "conditions": [
            ("knows", "?user", "C++"),
            ("knows", "?user", "DSA")
        ],
        "conclusion": (
            "has", "?user", "Programming Problem Solving Foundation"
        )
    },

    # R3: Database Fundamentals
    {
        "conditions": [
            ("knows", "?user", "SQL"),
            ("knows", "?user", "MySQL")
        ],
        "conclusion": (
            "knows_area", "?user", "Database Fundamentals"
        )
    },

    # R4: Web Development Basics
    {
        "conditions": [
            ("knows", "?user", "HTML"),
            ("knows", "?user", "CSS")
        ],
        "conclusion": (
            "knows_area", "?user", "Web Development Basics"
        )
    },

    # R5: Version Control
    {
        "conditions": [
            ("knows", "?user", "Git"),
            ("knows", "?user", "GitHub")
        ],
        "conclusion": (
            "knows_area", "?user", "Version Control"
        )
    },

    # R6: Java Database Connectivity
    {
        "conditions": [
            ("knows", "?user", "Java"),
            ("knows", "?user", "JDBC")
        ],
        "conclusion": (
            "knows_area", "?user", "Java Database Connectivity"
        )
    },

    # R7: Desktop Application Development
    {
        "conditions": [
            ("knows", "?user", "Java"),
            ("knows", "?user", "Java Swing")
        ],
        "conclusion": (
            "can_develop", "?user", "Desktop Applications"
        )
    },

    # R8: Data Analysis
    {
        "conditions": [
            ("knows", "?user", "Python"),
            ("knows", "?user", "Pandas")
        ],
        "conclusion": (
            "knows_area", "?user", "Data Analysis"
        )
    },

    # R9: Numerical Computing
    {
        "conditions": [
            ("knows", "?user", "Python"),
            ("knows", "?user", "NumPy")
        ],
        "conclusion": (
            "knows_area", "?user", "Numerical Computing"
        )
    },

    # R10: Academic Project Experience
    {
        "conditions": [
            ("built", "?user", "College Placement Tracker")
        ],
        "conclusion": (
            "has", "?user", "Academic Project Experience"
        )
    },

    # R11: Application Development Experience
    {
        "conditions": [
            ("built", "?user", "Food Order Management System")
        ],
        "conclusion": (
            "has", "?user", "Application Development Experience"
        )
    },

    # R12: Graph Algorithm Experience
    {
        "conditions": [
            ("built", "?user", "Smart Route Optimizer"),
            ("uses", "?user", "Dijkstra")
        ],
        "conclusion": (
            "has", "?user", "Graph Algorithm Experience"
        )
    },

    # R13: Backend Developer Eligibility
    {
        "conditions": [
            ("eligible", "?user", "Software Developer"),
            ("knows_area", "?user", "Database Fundamentals")
        ],
        "conclusion": (
            "eligible", "?user", "Backend Developer"
        )
    },

    # R14: Entry-Level Developer Suitability
    {
        "conditions": [
            ("eligible", "?user", "Software Developer"),
            ("has", "?user", "Academic Project Experience")
        ],
        "conclusion": (
            "suitable_for", "?user", "Entry-Level Developer Role"
        )
    },

    # R15: Algorithmic Problem-Solving Experience
    {
        "conditions": [
            ("has", "?user", "Programming Problem Solving Foundation"),
            ("has", "?user", "Graph Algorithm Experience")
        ],
        "conclusion": (
            "has", "?user", "Algorithmic Problem Solving Experience"
        )
    }
]


# ----------------------------------
# 3. CAREER TOPICS
# ----------------------------------

TOPICS = {
    "skills": [
        "Programming Languages",
        "Data Structures and Algorithms",
        "Database Management",
        "Object-Oriented Programming",
        "Web Development",
        "Git and GitHub",
        "Problem Solving",
        "Software Development"
    ],

    "resume": [
        "Contact Information",
        "Professional Summary",
        "Education",
        "Technical Skills",
        "Projects",
        "Internships",
        "Certifications",
        "Achievements"
    ],

    "roadmap": [
        "Programming Fundamentals",
        "Data Structures and Algorithms",
        "Database Management",
        "Object-Oriented Programming",
        "Version Control",
        "Practical Projects",
        "Interview Preparation"
    ],

    "interview": [
        "Programming",
        "Data Structures",
        "DBMS",
        "Operating Systems",
        "Computer Networks",
        "Object-Oriented Programming",
        "HR Questions"
    ]
}


# ----------------------------------
# 4. GET FACTS
# ----------------------------------

def get_facts():
    return FACTS.copy()


# ----------------------------------
# 5. GET RULES
# ----------------------------------

def get_rules():
    return RULES.copy()


# ----------------------------------
# 6. GET TOPIC INFORMATION
# ----------------------------------

def get_topic(topic):
    topic = topic.lower().strip()
    return TOPICS.get(topic, []).copy()