from typing import Union
from datetime import datetime
import requests as r

def normalizeGithubLink(link: str) -> Union[str, bool]: 
    try:
        if "github.com" in link:
            if link.startswith("https://"):
                return link, False
            elif link.startswith("http://"):
                link = link[7:]
                return "https://" + link, False
            else:
                return "https://" + link, False
        else:
            return "Invalid link", True
    except AttributeError:
        return "empty repo", True


def repoExists(githubRepo: str) -> bool:

    githubRepo = githubRepo[19:]

    try:
        response = r.get(url=f"https://api.github.com/repos/{githubRepo}")
    except r.exceptions.ConnectionError:
        return False

    # print(f"Status code: {response.status_code}")

    if response.status_code == 200:
        return True
    else:
        return False

def TimeFormatGood(time: str) -> bool:
        format = "%d-%m-%Y %H:%M:%S"

        try:
            datetime.strptime(time, format)
            # print("True")
            return True
        except ValueError:
            # print("False")
            return False


if __name__ == "__main__":
    link, err = normalizeGithubLink("")
    if err:
        print(err)
    else:
        print(link)