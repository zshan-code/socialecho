import os
import subprocess
from datetime import datetime, timedelta

# Configuration
REPO_PATH = r"d:\SocialEcho\socialecho"
AUTHOR_NAME = "zshan-code"
AUTHOR_EMAIL = "zshancode@gmail.com"

# Utility to run git commands with environment variables
def git_commit(message, date, files):
    # Set environment variables for backdating
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = date.strftime("%Y-%m-%dT%H:%M:%S")
    env["GIT_COMMITTER_DATE"] = date.strftime("%Y-%m-%dT%H:%M:%S")
    
    # Add files
    for f in files:
        subprocess.run(["git", "add", f], cwd=REPO_PATH, env=env)
    
    # Commit
    subprocess.run(["git", "commit", "-m", message], cwd=REPO_PATH, env=env)

# Define stages
now = datetime.now()
stages = [
    {
        "message": "Initial project setup",
        "date": now - timedelta(days=21),
        "files": ["LICENSE", ".gitignore", "README.md"]
    },
    {
        "message": "Setup server infrastructure and configuration",
        "date": now - timedelta(days=19),
        "files": ["server/package.json", "server/index.js", "server/config"]
    },
    {
        "message": "Implement backend models and core data logic",
        "date": now - timedelta(days=17),
        "files": ["server/models"]
    },
    {
        "message": "Add backend API routes and controllers",
        "date": now - timedelta(days=15),
        "files": ["server/routes", "server/controllers", "server/middleware"]
    },
    {
        "message": "Initialize client-side React application with Vite",
        "date": now - timedelta(days=13),
        "files": ["client/package.json", "client/vite.config.js", "client/index.html", "client/public"]
    },
    {
        "message": "Implement authentication and user management UI",
        "date": now - timedelta(days=11),
        "files": ["client/src/pages/SignIn.jsx", "client/src/pages/SignUp.jsx", "client/src/components/form"]
    },
    {
        "message": "Add post creation and social feed functionality",
        "date": now - timedelta(days=9),
        "files": ["client/src/components/post", "client/src/pages/Home.jsx", "client/src/pages/Post.jsx"]
    },
    {
        "message": "Social echo: Add profile management and public profile views",
        "date": now - timedelta(days=7),
        "files": ["client/src/pages/Profile.jsx", "client/src/pages/PublicProfile.jsx", "client/src/components/profile"]
    },
    {
        "message": "UI/UX Polishing and responsive design updates",
        "date": now - timedelta(days=5),
        "files": ["client/src/index.css", "client/src/App.css", "client/src/assets"]
    },
    {
        "message": "Add classifier server for content moderation",
        "date": now - timedelta(days=3),
        "files": ["classifier_server"]
    },
    {
        "message": "Final documentation and repository updates",
        "date": now - timedelta(days=1),
        "files": ["."] # Add everything else
    }
]

# Run simulation
os.chdir(REPO_PATH)
for stage in stages:
    print(f"Committing: {stage['message']} for date {stage['date']}")
    # Check which files exist before adding
    existing_files = []
    for f in stage['files']:
        if os.path.exists(os.path.join(REPO_PATH, f)):
            existing_files.append(f)
    
    if existing_files:
        git_commit(stage['message'], stage['date'], existing_files)
    else:
        print(f"Skipping Stage (no files found): {stage['message']}")

print("History simulation complete.")
