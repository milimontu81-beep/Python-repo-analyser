# GitHub Repository Analyser

A Python-based project that uses the GitHub REST API to retrieve, analyse, and store GitHub repository information using SQLite.

## Features

- Search GitHub users by username.
- Fetch repository information using the GitHub REST API.
- Handle API pagination.
- Display repository names, sizes, stars, and programming languages.
- Calculate star-to-size ratios.
- Generate repository summary reports.
- Store repository information in an SQLite database.
- Use JSON to serialize repository lists.
- Retrieve previously saved GitHub user information.
- Search and filter individual repositories.

## Technologies Used

- Python
- Requests
- GitHub REST API
- SQLite3
- JSON

## Repository Information

For each repository, the analyser retrieves:

- Repository name
- Repository size
- Star count
- Programming language
- Star-to-size ratio

The analyser also calculates:

- Total repositories
- Total stars
- Largest repository
- Smallest repository
- Most-starred repository
- Least-starred repository
- Highest star-to-size ratio
- Lowest star-to-size ratio

## Database Integration

SQLite is used to store repository information.

The application supports:

- Saving GitHub user information.
- Storing individual repository details.
- Retrieving previously saved information.
- Displaying saved repository data without fetching it again.

JSON serialization is used to store repository name lists in the database.

## Live Testing

Tested using the GitHub username:

`milimontu81-beep`

Test results:

- Repositories retrieved: 5
- Total stars: 8
- Repository information successfully stored in SQLite.
- Previously saved user information successfully retrieved.
- Repository filtering tested successfully.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/milimontu81-beep/Python-repo-analyser.git
