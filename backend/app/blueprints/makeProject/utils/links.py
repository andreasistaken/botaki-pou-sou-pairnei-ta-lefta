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

def repo_exists(link: str) -> tuple[bool, int | str]:

    parsed = urlsplit(link).path
    parsed = parsed.split("/", 2)

    username = parsed[1]
    repo_name = parsed[2]
    

    try:
        response = requests.get(f"https://api.github.com/repos/{username}/{repo_name}",
                                timeout=5
                                )
    except requests.exceptions.ConnectionError:
        return False, "connection error"

    if response.status_code in (401, 403, 404):
        return False, response.status_code


if __name__ == "__main__":
    
    # testing

    print(repo_exists("github.com/andreasistaken/botaki-pou-sou-pairnei-ta-lefta"))