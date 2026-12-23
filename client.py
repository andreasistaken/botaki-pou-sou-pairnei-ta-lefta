from requests import post
import argparse

def send_request():
    ...

response = post("http://localhost:3000/make-project",
                json={
                    "name": "very good business idea",
                    "deadline": "will fix later.",
                    "description": "very descriptive description describing the thing",
                    "repo": "https://github.com/andreasistaken/botaki-pou-sou-pairnei-ta-lefta",
                    "amount": None
                })

print(response.text)