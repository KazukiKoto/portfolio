from typing import List, Dict

# Simple in-memory project list
class Project:
    def __init__(self, id: int, title: str, description: str, tags: List[str], link: str):
        self.id = id
        self.title = title
        self.description = description
        self.tags = tags
        self.link = link

sample_projects = [
    Project(
        id=1,
        title="Cybersecurity Dashboard",
        description="A dashboard for monitoring security events.",
        tags=["Python", "FastAPI", "Dashboard"],
        link="https://github.com/YOUR_GITHUB_USERNAME/cyber-dashboard"
    ).__dict__,
    Project(
        id=2,
        title="Portfolio Website",
        description="React + Tailwind personal portfolio.",
        tags=["React", "Tailwind", "Frontend"],
        link="https://github.com/YOUR_GITHUB_USERNAME/portfolio-frontend"
    ).__dict__,
]
