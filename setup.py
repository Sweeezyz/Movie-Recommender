from setuptools import setup

with open("README.md", "r") as fh:
    long_description = fh.read()

AUTHOR = "Siva Durga"
SRC_REPO = 'src'
LIST_OF_REQUIREMENTS = ['streamlit']

setup(
    name = SRC_REPO,
    version =  "0.0.1",
    author = AUTHOR,
    author_email = "youremail",
    description='A Streamlit app to recommend movies',
    install_requires=LIST_OF_REQUIREMENTS,
    python_requires='>=3.7'
)