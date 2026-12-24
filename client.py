from requests import post

def send_request():
    ... #later

response = post("http://localhost:3000/make-project",
                json={
                    "name": "very good business idea",
                    "deadline": "will fix later.",
                    "description": "very descriptive description describing the thing",
                    "repo": "https://github.com/andreasistaken/botaki-pou-sou-pairenei-ta-lefta",
                    "amount": 3
                })

print(response.text)
print(response.status_code)