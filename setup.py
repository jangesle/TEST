"""
Setup configuration for Task Manager CLI.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the contents of README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text()

setup(
    name="task-manager-cli",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A simple command-line task management application",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/task-manager-cli",
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/task-manager-cli/issues",
        "Documentation": "https://github.com/yourusername/task-manager-cli#readme",
        "Source Code": "https://github.com/yourusername/task-manager-cli",
    },
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Office/Business",
        "Topic :: Utilities",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "click>=8.0.0",
        "colorama>=0.4.4",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=3.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
            "mypy>=0.950",
        ],
    },
    entry_points={
        "console_scripts": [
            "task-manager=taskmanager.cli:cli",
        ],
    },
    keywords="task manager todo cli command-line productivity",
    include_package_data=True,
    zip_safe=False,
)
