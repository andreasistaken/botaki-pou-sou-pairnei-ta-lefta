from urllib.parse import urlsplit
import string

def normalize_github_link(link: str) -> tuple[ str | None , str | None ]: 

    if len(link) == 0:
        return None, "No link was provided."

    parsed = urlsplit(link)

    if parsed.hostname not in ("github.com", "www.github.com"):
        return None, "Link provided is not a GitHub link."

    if not parsed.path:
        return None, "The link provided is missing the path to the repo."

    if parsed.path.count("/") != 2:
        return None, "The link provided is incomplete."
    
    return parsed.hostname + parsed.path.rstrip(string.punctuation) , None

import requests

def repo_exists(link: str) -> bool:
    parts = link.split("/", 2)

    username = parts[1]
    repo_name = parts[2]

    try:
        response = requests.get(f"https://api.github.com/repos/{username}/{repo_name}")
    except requests.exceptions.Timeout:
        return False
    except requests.exceptions.ConnectionError:
        return False

    return response.status_code == 200

if __name__ == "__main__":
    
    # testing

    print(repo_exists("github.com/andreasistaken/botaki-pou-sou-pairnei-ta-lefta"))