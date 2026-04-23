#!/usr/bin/python3
#post_m.py

import requests

url = "http://www.haad.ai"

info = {"name": "Anvar"}
post = requests.post(url, data=info)

print(post.text)