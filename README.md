 # Python Repo Analyser

A Python project that analyzes public GitHub repositories using the GitHub REST API. It retrieves repository data, calculates statistics, ranks repositories, and allows users to search for specific repositories.

## Features

### Version 1 — Repository Analysis

- **GitHub API Integration:** Fetches public repositories for a specified GitHub username.
- **Automatic Pagination:** Retrieves repositories across multiple pages.
- **Repository Statistics:** Displays repository names, programming languages, stars, and sizes.
- **Language Analysis:** Counts repositories by programming language.
- **Star Analysis:** Calculates the total stars across repositories.
- **Repository Ranking:** Sorts repositories by stars and size.
- **Ratio Analysis:** Calculates the star-to-size ratio for repositories with non-zero size.
- **Repository Search:** Searches for repositories by name, ignoring letter case.
- **Error Handling:** Handles invalid usernames, HTTP errors, and request timeouts.
- **Empty Results Handling:** Handles users with no public repositories.

### Version 2 — SQLite Database Integration

- **Database Integration:** Uses SQLite to store GitHub repository information.
- **Repository Storage:** Saves individual repository details, including name, size, stars, star-to-size ratio, and programming language.
- **User Data Storage:** Stores GitHub usernames and repository summary information.
- **JSON Serialization:** Uses JSON to serialize and retrieve repository name lists.
- **Saved User Retrieval:** Allows users to view previously saved GitHub account information.
- **Repository Filtering:** Searches and filters repositories from saved database records.
- **Summary Report:** Displays total repositories, total stars, largest and smallest repositories, most and least starred repositories, and highest and lowest star-to-size ratios.
- **Database Persistence:** Keeps saved information available between program runs.

## Technologies Used

- Python
- Requests library
- GitHub REST API
- SQLite3
- JSON
- Dictionaries, lists, loops, and functions

## Requirements

- Python 3
- Requests library
- Internet connection

**Note:** SQLite3 and JSON are included in Python's standard library.

## Installation

Install the required Requests library:

```bash
pip install requests