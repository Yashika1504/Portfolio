from flask import Flask, render_template

app = Flask(__name__)

# ---------------------------------------------------------------------------
# All portfolio content lives here as plain Python data. Edit this dict to
# update the site -- nothing in templates/index.html needs to change.
# ---------------------------------------------------------------------------
PROFILE = {
    "name": "Yashika Sharma",
    "role": "Software Engineer, AI/ML",
    "tagline": "MCA 2nd Year @ S.G.S.I.T.S, Indore",
    "email": "yashika.sharma15112004@gmail.com",
    "phone": "+91-7879293596",
    "location": "Indore, Madhya Pradesh, India",
    "bio": (
        "I'm a full-stack developer working toward becoming an AI/ML software "
        "engineer -- someone who doesn't just consume models but builds and "
        "ships the systems around them. My healthcare risk-classification "
        "project paired a trained ML model with real APIs, dashboards and a "
        "usable UI, and that end-to-end shape -- data in, intelligence in the "
        "middle, product out -- is the kind of work I want to keep doing. "
        "Day to day I build full-stack platforms at ICAR-NSRI in Python, "
        "Java and modern JS, while going deeper into ML fundamentals and "
        "applied LLM tooling on the side."
    ),
    "terminal_lines": [
        "$ whoami",
        "yashika_sharma -- swe, aiml_track",
        "$ cat goals.txt",
        "ship ML-powered products  |  deepen DS/ML fundamentals  |  MCA'27",
    ],

    "education": [
        {"degree": "Post Graduation (MCA)", "board": "RGPV",
         "institute": "S.G.S.I.T.S, Indore", "year": "2027",
         "score": "8.00 CGPA (1st Yr)"},
        {"degree": "Graduation (BCA)", "board": "DAVV",
         "institute": "S.P.I.P.S, Indore", "year": "2025",
         "score": "7.95 CGPA"},
        {"degree": "12th", "board": "CBSE",
         "institute": "A.M.N.G.S, Indore", "year": "2022", "score": "63%"},
        {"degree": "10th", "board": "CBSE",
         "institute": "Vidyasagar School, Indore", "year": "2020", "score": "56%"},
    ],

    "experience": [
        {
            "org": "ICAR - National Soybean Research Institute (ICAR-NSRI), Indore",
            "role": "Full Stack Web Developer",
            "period": "May 2026 -- Present",
            "points": [
                "Develop web applications for soybean plant pathology research and disease management.",
                "Design and implement full-stack solutions for disease surveillance, data management, and research workflow automation.",
                "Collaborate with scientists and researchers to build scalable digital platforms for agricultural research.",
            ],
        },
        {
            "org": "Freelance -- HT Commerce Class",
            "role": "Full Stack Web Developer",
            "period": "Mar 2025 -- Jul 2025",
            "points": [
                "Developed and deployed a full-stack web application for an educational coaching institute.",
                "Integrated automated inquiry management features to enhance user interaction.",
                "Designed responsive, user-friendly interfaces to improve accessibility and engagement.",
            ],
        },
    ],

    "projects": [
        {
            "name": "Smart Healthcare Appointment & Risk Classification System",
            "period": "Mar 2026",
            "stack": ["Python", "Machine Learning", "FastAPI", "React.js", "PostgreSQL"],
            "featured": True,
            "points": [
                "Trained a symptom-based disease risk classification model and served it for preliminary health risk assessment.",
                "Wrapped the model behind a prediction REST API alongside patient records, appointment booking and doctor scheduling APIs.",
                "Built dashboards to surface appointment trends, model-driven risk categories, and doctor-wise consultation load.",
                "Full-stack system end to end: patient registration, doctor availability, scheduling, and email/SMS reminders.",
            ],
        },
        {
            "name": "Examora -- Smart Online Examination System",
            "period": "Jan 2026",
            "stack": ["Java", "Spring Boot", "SQL", "REST APIs"],
            "featured": False,
            "points": [
                "Secure online examination platform with authentication, timed tests, automated evaluation.",
                "RESTful APIs for efficient test management and scalable data handling.",
                "Responsive UI with real-time validation and performance tracking.",
            ],
        },
        {
            "name": "Memory Management System",
            "period": "Jan 2026",
            "stack": ["Java", "React", "Spring Boot"],
            "featured": False,
            "points": [
                "Simulator implementing First Fit, Best Fit and Worst Fit allocation algorithms.",
                "REST APIs feeding a dynamic frontend that visualizes allocation and fragmentation in real time.",
                "Optimized allocation logic and edge-case handling for accuracy and performance.",
            ],
        },
    ],

    "achievements": [
        "Cleared the TCS Ignite Exam -- a nationwide assessment on programming, problem-solving and analytical skills.",
        "Received a job offer from Tata Consultancy Services (TCS) via the Ignite & Smart Hiring program.",
    ],

    "positions": [
        {
            "role": "Google Student Ambassador (GSA) 2026",
            "period": "May 2026 -- Present",
            "points": [
                "Building leadership, communication and collaboration skills through ambassador responsibilities.",
                "Promoting technology awareness, innovation and student community engagement.",
            ],
        },
        {
            "role": "Web Designer -- IEEE Women in Engineering (WIE)",
            "period": "Aug 2022 -- May 2023",
            "points": [
                "Designed responsive web pages using HTML, CSS and Bootstrap for WIE events.",
                "Managed website updates and ensured a mobile-friendly experience.",
            ],
        },
    ],

    "skills": {
        "AI / ML & Data": ["Python", "Machine Learning", "pandas", "NumPy", "Matplotlib", "Seaborn", "Google Colab"],
        "AI Dev Tools": ["Claude Code", "Ollama (LLM Integration)", "ChatGPT"],
        "Languages": ["Python", "Java", "SQL"],
        "Web": ["HTML5", "CSS3", "JavaScript", "Bootstrap 5", "React.js"],
        "Frameworks & Backend": ["FastAPI", "Django", "Flask", "Spring Boot"],
        "Tools & Platforms": ["Git & GitHub", "Postman", "Figma", "Linux (Ubuntu)"],
    },

    "learning_focus": [
        "Deepening ML fundamentals -- algorithms, model evaluation, and applied statistics.",
        "Exploring LLM tooling and local model workflows (Ollama).",
        "Aiming to pair every ML model I train with a real, deployable product around it.",
    ],

    "courses": [
        "Advanced Data Structures", "Operating Systems", "Database Management Systems",
        "Computer Networks", "Software Engineering", "Java Programming",
        "Data Structures and Algorithms", "Computer Organization and Architecture",
        "Python Programming",
    ],
}


@app.route("/")
def index():
    return render_template("index.html", p=PROFILE)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
