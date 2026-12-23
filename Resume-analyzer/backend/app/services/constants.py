SKILLS_DB = [
    # PROGRAMMING LANGUAGES
    "python", "java", "c++", "c#", "javascript", "typescript",
    "go", "golang", "rust", "php", "ruby", "swift", "kotlin",
    "scala", "perl", "r", "matlab", "dart", "lua",

    # FRONTEND
    "html", "css", "sass", "less",
    "react", "angular", "vue", "svelte",
    "redux", "next.js", "gatsby",
    "bootstrap", "tailwind css",
    "webpack", "vite", "babel",

    # BACKEND & APIS
    "node.js", "express", "django", "flask", "fastapi",
    "spring boot", "laravel", ".net", "asp.net",
    "rest", "rest api", "graphql", "soap",
    "microservices", "api",

    # DATABASES
    "sql", "mysql", "postgresql", "sqlite",
    "mongodb", "redis", "cassandra",
    "oracle", "nosql",

    # CLOUD & DEVOPS
    "aws", "azure", "google cloud", "gcp",
    "docker", "kubernetes", "k8s",
    "jenkins", "ci/cd",
    "git", "github", "gitlab",
    "nginx", "apache",
    "terraform", "ansible",

    # DATA / ML
    "pandas", "numpy", "scikit-learn",
    "tensorflow", "keras", "pytorch",
    "machine learning", "deep learning",
    "nlp", "computer vision",
    "data analysis", "data science",
    "jupyter", "matplotlib", "seaborn",

    # MOBILE
    "android", "ios",
    "react native", "flutter",
    "swiftui",

    # SOFTWARE PRACTICES
    "agile", "scrum", "kanban",
    "object oriented programming", "oop",
    "functional programming",
    "design patterns",
    "testing", "unit testing",

    # BUSINESS / OPERATIONS
    "project management",
    "business analysis",
    "operations management",
    "supply chain",
    "logistics",
    "inventory management",
    "process optimization",

    # DESIGN
    "ui/ux", "figma", "graphic design",
    "wireframing", "prototyping",
    "user research",

    # SECURITY
    "cybersecurity",
    "network security",
    "authentication",
    "authorization",

    "risk management",
    "stakeholder management",
    "strategic planning",
    "warehouse",
    "inventory",
    "procurement",
    "operations",
    "lean",

    # HEALTHCARE
    "patient care", "ehr", "hipaa",
    "clinical research", "nursing",

    # SOFT SKILLS (LIMITED)
    "communication",
    "leadership",
    "problem solving",
    "teamwork",
    "critical thinking"
]

# Other common spellings of a skill in SKILLS_DB.
# Hyphens and spaces are already treated as equal, so they need no entry here.
SKILL_VARIANTS = {
    "node.js": ["nodejs"],
    "next.js": ["nextjs"],
    "scikit-learn": ["sklearn"],
    "ui/ux": ["ux/ui"],
}

# Skills that are also everyday words. Only these exact spellings count.
CASE_SENSITIVE_SKILLS = {
    "go": ["Go", "GO"],
    "r": ["R"],
    "rest": ["REST", "RESTful"],
    "less": ["LESS"],
    "express": ["Express", "Express.js", "ExpressJS"],
    "swift": ["Swift"],
    "rust": ["Rust"],
    "soap": ["SOAP"],
    "lean": ["Lean", "LEAN"],
}

DOMAIN_SKILLS = {
    "software": {
        "python", "java", "c++", "javascript", "typescript", "react", "node.js",
        "fastapi", "django", "flask", "sql", "docker", "git", "rest", "api",
        "microservices", "kubernetes", "aws", "azure"
    },

    "data": {
        "python", "pandas", "numpy", "scikit-learn", "tensorflow",
        "pytorch", "nlp", "machine learning", "data analysis"
    },

    "logistics": {
        "supply chain", "logistics", "warehouse", "inventory",
        "lean", "kanban", "operations", "procurement"
    },

    "business": {
        "project management", "business analysis", "stakeholder management",
        "strategic planning", "risk management"
    },

    "design": {
        "ui/ux", "figma", "wireframing", "prototyping", "graphic design"
    },

    "healthcare": {
        "patient care", "ehr", "hipaa", "clinical research", "nursing"
    }
}


ACTION_VERBS = [
    'achieve', 'advise', 'analyze', 'architect', 'automate', 'author',
    'build', 'catalyze', 'chair', 'coach', 'collaborate', 'conceive',
    'configure', 'create', 'drive', 'decrease', 'design', 'develop',
    'deploy', 'direct', 'engineer', 'establish', 'execute', 'facilitate',
    'found', 'formalize', 'generate', 'guide', 'implement', 'improve',
    'increase', 'influence', 'inspire', 'institute', 'integrate', 'interview',
    'launch', 'lead', 'manage', 'mentor', 'mobilize', 'motivate', 'negotiate',
    'optimize', 'orchestrate', 'overhaul', 'pioneer', 'quantify', 'recruit',
    'redesign', 'reduce', 'retain', 'revamp', 'shape', 'spearhead',
    'streamline', 'supervise', 'systematize', 'teach', 'train', 'unify', 'win'
]