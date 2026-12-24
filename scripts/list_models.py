import os
from google import genai

with open('api_keys.txt', 'r') as f:
    api_key = f.readline().strip()
    
client = genai.Client(api_key=api_key)
for m in client.models.list():
    if 'flash' in m.name:
        print(m.name)
