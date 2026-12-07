
import streamlit as st

from database.db import create_table

from services.github_collector import fetch_repositories

from database.crud import (
    insert_repositories,
    get_repositories,
    get_repository,
)
# Page setup
st.set_page_config(
    page_title="GitHub Data Collector",
    page_icon="🐙",
    layout="wide"
)

create_table()


st.title("🐙 GitHub Repository Data Collector")
st.caption("Search GitHub repositories and store them in SQLite.")


# Search section
st.header("Search Repositories")

topic = st.text_input(
    "Enter a topic",
    placeholder="Eg:- python, agentic rag, gen ai..."
)

if st.button("Search GitHub", type="primary"):

    if topic.strip():

        try:
            repositories = fetch_repositories(topic.strip())

            insert_repositories(repositories, topic.strip())

            st.success(f"Fetched {len(repositories)} repositories!")

            for repo in repositories:

                with st.container(border=True):

                    st.subheader(repo["name"])

                    st.caption(f"👤 {repo['owner']['login']}")

                    st.write(
                        repo.get("description")
                        or "No description available."
                    )

                    col1, col2, col3 = st.columns(3)

                    col1.metric("⭐ Stars", repo["stargazers_count"])
                    col2.metric("🍴 Forks", repo["forks_count"])
                    col3.metric("🐛 Issues", repo["open_issues_count"])

                    st.caption(
                        f"Language: {repo.get('language') or 'Unknown'}"
                    )

                    st.link_button(
                        "View on GitHub",
                        repo["html_url"]
                    )

        except Exception as error:
            st.error(f"Something went wrong: {error}")

    else:
        st.warning("Please enter a topic.")


# Stored repositories
st.divider()

st.header("💾 Stored Repositories")

repositories = get_repositories()

if repositories:

    topics = sorted(set(
        repo["search_topic"] for repo in repositories
    ))

    for topic_name in topics:

        topic_repositories = [
            repo for repo in repositories
            if repo["search_topic"] == topic_name
        ]

        with st.expander(
            f"{topic_name} ({len(topic_repositories)} repositories)"
        ):

            for repo in topic_repositories:

                with st.container(border=True):

                    st.subheader(repo["repo_name"])

                    st.caption(f"👤 {repo['owner']}")

                    st.write(
                        repo["description"]
                        or "No description available."
                    )

                    col1, col2 = st.columns(2)

                    col1.metric("⭐ Stars", repo["stars"])
                    col2.metric("🍴 Forks", repo["forks"])

                    st.caption(
                        f"Language: {repo['language'] or 'Unknown'}"
                    )

                    st.link_button(
                        "View on GitHub",
                        repo["repo_url"]
                    )

else:
    st.info("No saved repositories. Search for a topic first.")
