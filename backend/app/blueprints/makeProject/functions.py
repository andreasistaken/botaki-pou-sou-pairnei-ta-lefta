from urllib.parse import urlsplit
import string

def normalizeGithubLink(link: str) -> tuple[str | None , str | None ]: 

    if len(link) == 0:
        return None, "No link was provided."

    parsed = urlsplit(link)

    if parsed.hostname not in ("github.com", "www.github.com"):
        return None, "Link provided is not a GitHub link."

    if not parsed.path:
        return None, "The link provided is missing the path to the repo."

    if parsed.path.count("/") < 2:
        return None, "The link provided is incomplete."
    
    return parsed.hostname + parsed.path.rstrip(string.punctuation) , None

if __name__ == "__main__":
    
    # testing
    
    link, err = normalizeGithubLink("https://github.com/andreasistaken/botaki///")
    if err:
        print(err)
    else:
        print(link)