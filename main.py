
from services.github_collector import fetch_repositories
from database.db import create_table
from database.crud import insert_repositories, get_repositories


# Create database table
create_table()

# Get topic from user
topic = input("Enter GitHub search topic: ").strip()

if topic:

    # Fetch repositories from GitHub
    repositories = fetch_repositories(topic)

    print(f"\nFetched {len(repositories)} repositories.")

    # Display repositories
    for repo in repositories:
        print("-------------------------")
        print("Name:", repo["name"])
        print("Owner:", repo["owner"]["login"])
        print("Stars:", repo["stargazers_count"])
        print("Language:", repo["language"])

    # Store repositories in SQLite
    inserted = insert_repositories(repositories, topic)

    print(f"\nNew repositories saved: {inserted}")

    # Read stored repositories
    saved_repositories = get_repositories()

    print("Total repositories in database:", len(saved_repositories))

else:
    print("Please enter a valid topic.")
