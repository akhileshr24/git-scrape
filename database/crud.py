
from database.db import get_connection


# CREATE: Insert GitHub API repositories
def insert_repositories(repositories, topic):

    conn = get_connection()

    try:
        cursor = conn.executemany("""
            INSERT OR IGNORE INTO repositories (
                repo_id,
                repo_name,
                owner,
                description,
                language,
                stars,
                forks,
                repo_url,
                search_topic
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, [
            (
                repo["id"],
                repo["name"],
                repo["owner"]["login"],
                repo.get("description"),
                repo.get("language"),
                repo["stargazers_count"],
                repo["forks_count"],
                repo["html_url"],
                topic
            )
            for repo in repositories
        ])

        conn.commit()
        return cursor.rowcount

    finally:
        conn.close()


# READ: Get all repositories
def get_repositories():

    conn = get_connection()

    try:
        cursor = conn.execute("""
            SELECT * FROM repositories
            ORDER BY search_topic, stars DESC
        """)

        return [dict(row) for row in cursor.fetchall()]

    finally:
        conn.close()


# READ: Get one repository
def get_repository(repo_id):

    conn = get_connection()

    try:
        cursor = conn.execute("""
            SELECT * FROM repositories
            WHERE repo_id = ?
        """, (repo_id,))

        row = cursor.fetchone()

        return dict(row) if row else None

    finally:
        conn.close()


# UPDATE: Update repository information
def update_repository(repo_id, stars, forks, description):

    conn = get_connection()

    try:
        cursor = conn.execute("""
            UPDATE repositories
            SET stars = ?,
                forks = ?,
                description = ?
            WHERE repo_id = ?
        """, (stars, forks, description, repo_id))

        conn.commit()

        return cursor.rowcount > 0

    finally:
        conn.close()


# DELETE: Delete a repository
def delete_repository(repo_id):

    conn = get_connection()

    try:
        cursor = conn.execute("""
            DELETE FROM repositories
            WHERE repo_id = ?
        """, (repo_id,))

        conn.commit()

        return cursor.rowcount > 0

    finally:
        conn.close()
