# 🐙 GitHub Repository Data Collector

A simple Streamlit app that searches GitHub repositories by topic and stores them in a local SQLite database.

![GitHub Data Collector UI](ui/github_repo_ui.png)

## Features
- Search GitHub repositories by topic using the GitHub API
- View repository details (stars, forks, open issues, language, and GitHub link)
- Store and browse fetched repositories in SQLite (`github.db`)

## Tech Stack
- **Python** 3.12+
- **Streamlit**
- **httpx**
- **pandas**
- **SQLite**

## Quick Start

1. **Install dependencies**
   ```bash
   uv sync
   ```

2. **Run the app**
   ```bash
   uv run streamlit run app.py
   ```
