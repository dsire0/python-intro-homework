from importlib.metadata import version

import requests

# Warmup 4: Virtual Environment Setup
# Set up a virtual environment for your project, install the requests library, and generate a requirements.txt with pip freeze. Then write a short script that imports requests and prints its version. Paste the contents of your requirements.txt as a comment at the top of the file. The example below shows the format — your package list and version numbers will differ depending on when you install:

# # requirements.txt contents:
# # certifi==2024.2.2
# # charset-normalizer==3.3.2
# # idna==3.6
# # requests==2.31.0
# # urllib3==2.2.1
# Example output — your version number will differ:

# requests version: 2.31.0
# Save as: warmup4.py

# region assignment

# certifi==2026.11.20
# charset-normalizer==3.5.3
# idna==3.20
# pip==26.3
# -e file:///D:/WinDev/WinGitRepos/python-intro-homework
# requests==2.34.2
# urllib3==2.8.0


# Problem = Warning: "__version__" is not exported from module "requests"
def main() -> None:
    print(requests.__version__)
    print(version(distribution_name="requests"))


""" 
The main problem I face with everything related to Code and languages is a lack of easily accessible and readable documentation for code.
The `version` definition is simple enough (Now that I can read type hints better) but it lacks clarity and examples
```
(function) def version(distribution_name: str) -> str

Get the version string for the named package.

:param distribution_name: The name of the distribution package to query.
:return: The version string for the package as defined in the package's
 "Version" metadata key.
```
The requests package actually has helpful info and link to more docs.

The general issues I find:
The definition is not colorized
There are no examples (I need multiple not one)
I have no idea where to find expanded definitions (Not the code reference for the definitons but online docs)
Online docs generally have the same issues
Overall I'm bitching because this is the largest hurdle I face. As I can spend an egregious amount:
  - Finding the right docs (Multiple web browser tabs)
  - Understanding the docs (Advanced jargon I do not understand yet)
  - Trying to implement
I can not advance to a next step of any given lesson or topic without understanding the step prior. 
So when something does not explain how it works or I don't get it, I cannot move on to the next step.
"""

if __name__ == "__main__":
    main()
