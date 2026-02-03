from setuptools import setup, find_packages

setup(
    name="agent-ad-tool",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "typer>=0.9.0",
        "rich>=13.0.0",
        "pyyaml>=6.0.0",
        "pathlib>=1.0.1",
    ],
    entry_points={
        "console_scripts": [
            "agent-ad=src.cli.main:app", # Sub-step 12.4.1: Installation script
        ],
    },
)
