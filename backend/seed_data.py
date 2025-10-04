# Seed data for Angeline's portfolio
from datetime import datetime

ANGELINE_PORTFOLIO_DATA = {
    "personal": {
        "name": "Angeline Hephzibah J",
        "title": "Full-Stack Developer & Game Designer",
        "location": "Chennai, Tamil Nadu, India",
        "email": "angelinehephzibahj@gmail.com",
        "phone": "877833114",
        "linkedin": "in/angeline-h",
        "summary": "Motivated and adaptable tech enthusiast with hands-on experience in full-stack web development, cloud deployment, and game design. Skilled in modern tools and frameworks with a strong foundation in programming, DevOps, and data visualization."
    },
    "skills": [
        {
            "category": "Programming",
            "items": ["Python", "JavaScript", "Java", "C++", "C"],
            "level": 90
        },
        {
            "category": "Web Development",
            "items": ["Flask", "Vue.js", "HTML/CSS", "REST APIs"],
            "level": 85
        },
        {
            "category": "Game Development",
            "items": ["Unity", "Unreal Engine", "C#", "3D Modeling"],
            "level": 80
        },
        {
            "category": "Cloud & DevOps",
            "items": ["AWS", "Docker", "Terraform", "Jenkins"],
            "level": 75
        },
        {
            "category": "Data Science",
            "items": ["NumPy", "Pandas", "Matplotlib", "Statistics"],
            "level": 85
        },
        {
            "category": "Tools",
            "items": ["Git", "VS Code", "Postman", "Figma"],
            "level": 90
        }
    ],
    "projects": [
        {
            "id": 1,
            "title": "Parking Management App",
            "description": "Full-stack web application using Flask and SQLite to manage vehicle parking for users and administrators.",
            "technologies": ["Flask", "SQLite", "Python", "HTML/CSS", "JavaScript"],
            "features": ["User Authentication", "CRUD Operations", "Real-time Reservations", "Admin Dashboard"],
            "github_link": "https://github.com/23f3004447/Parking-App.git",
            "duration": "May 2025 - July 2025",
            "institution": "Indian Institute of Technology",
            "category": "web",
            "bg_color": "from-blue-500 to-cyan-500"
        },
        {
            "id": 2,
            "title": "Kimai Cloud Migration",
            "description": "Cloud infrastructure provisioning using Terraform with automated deployment via Jenkins and Docker.",
            "technologies": ["Terraform", "AWS EC2", "Jenkins", "Docker", "CloudWatch"],
            "features": ["Infrastructure as Code", "CI/CD Pipeline", "Security Groups", "Monitoring"],
            "github_link": "https://github.com/angelinedev/Cloud-Migration-Project.git",
            "duration": "June 2025",
            "institution": "TechForce",
            "category": "cloud",
            "bg_color": "from-emerald-500 to-teal-500"
        },
        {
            "id": 3,
            "title": "3D Endless Runner",
            "description": "Designed and implemented 3D environment with optimized player mechanics using Unity and C#.",
            "technologies": ["Unity", "C#", "3D Modeling", "Game Optimization"],
            "features": ["3D Environment Design", "Player Mechanics", "Performance Optimization", "Visual Quality"],
            "demo_link": "https://drive.google.com/drive/folders/18OiZZV5NWApWy5fCb8X1YxuLbogmGD9d",
            "duration": "July 2024",
            "institution": "DigAmenD Technology Pvt. Ltd.",
            "category": "game",
            "bg_color": "from-purple-500 to-pink-500"
        }
    ],
    "experience": [
        {
            "id": 1,
            "title": "Intern",
            "company": "SBV Technologies",
            "location": "Chennai, TN",
            "duration": "July 2025",
            "description": "Explored foundational principles of full stack development by collaborating on projects spanning both front-end and back-end technologies within cross-functional teams.",
            "type": "fullstack"
        },
        {
            "id": 2,
            "title": "Project Intern",
            "company": "TechForce",
            "location": "Chennai, TN",
            "duration": "June 2025",
            "description": "Assisted with development and deployment of project management dashboard. Supported DevOps engineering initiatives in cloud computing environments.",
            "type": "devops"
        },
        {
            "id": 3,
            "title": "Intern",
            "company": "Digamend",
            "location": "Chennai",
            "duration": "June 2024 - July 2024",
            "description": "Developed 2D game and 3D endless runner, improving gameplay mechanics and coding efficiency, resulting in 20% increase in user engagement.",
            "type": "gamedev"
        }
    ],
    "education": [
        {
            "id": 1,
            "degree": "Bachelor of Computer Science Engineering",
            "institution": "Jerusalem College of Engineering",
            "location": "Chennai, India",
            "duration": "2023 - 2027",
            "gpa": "8.57",
            "description": "Developing strong technical skills and deep understanding of programming, software development, and system design."
        },
        {
            "id": 2,
            "degree": "Bachelor of Science in Data Science and Applications",
            "institution": "Indian Institutes of Technology, Madras",
            "location": "Chennai, India",
            "duration": "2023 - 2027",
            "gpa": "8.04",
            "description": "Enhancing knowledge in programming, data science, and problem-solving with advanced computational insights."
        },
        {
            "id": 3,
            "degree": "High School",
            "institution": "Sri Chaitanya Techno School",
            "location": "Chennai",
            "duration": "2023",
            "gpa": "83%"
        }
    ],
    "certifications": [
        {"name": "Foundation Certification", "institution": "Indian Institutes of Technology", "year": "2024"},
        {"name": "Encrypt ID Competition", "institution": "Indian Institutes of Technology", "year": "2024"},
        {"name": "First Prize in Paper Presentation", "institution": "ISTE Student Chapter", "year": "2024"}
    ]
}