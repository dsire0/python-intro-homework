import os
import sys

import requests
from pydantic import BaseModel


class Agify(BaseModel):
    name: str
    age: int
    count: int


API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    sys.exit()
else:
    print("API key found.")

response: requests.Response = requests.get(url="https://api.agify.io/?name=michael")
if response.status_code != 200:
    print(f"Something went wrong: Status Code {response.status_code}")
    print(response.text)
else:
    print(f"Status code: {response.status_code}")
    data: Agify = Agify.model_validate(obj=response.json())

    print(f"Response:    {data} ")
