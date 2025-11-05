# ============================================================================
# FILE: setup.py
# ============================================================================
"""Setup script for PySpark Pipeline package."""

from setuptools import setup, find_packages
import os

# Read README for long description
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements
def read_requirements(filename):
    """Read requirements from file."""
    with open(filename, "r", encoding="utf-8") as f:
        return [
            line.strip() 
            for line in f 
            if line.strip() and not line.startswith("#") and not line.startswith("-r")
        ]

setup(
    name="pyspark-pipeline",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Production-ready PySpark data pipeline framework",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/pyspark-pipeline",
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/pyspark-pipeline/issues",
        "Documentation": "https://pyspark-pipeline.readthedocs.io/",
        "Source Code": "https://github.com/yourusername/pyspark-pipeline",
    },
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.9",
    install_requires=read_requirements("requirements.txt"),
    extras_require={
        "dev": read_requirements("requirements-dev.txt"),
        "aws": ["boto3>=1.28.0", "awscli>=1.29.0"],
        "azure": ["azure-storage-blob>=12.19.0", "azure-identity>=1.14.0"],
        "gcp": ["google-cloud-storage>=2.10.0"],
    },
    entry_points={
        "console_scripts": [
            "pyspark-pipeline=pyspark_pipeline.cli:main",
        ],
    },
    include_package_data=True,
    package_data={
        "pyspark_pipeline": ["config/*.yaml", "schemas/*.json"],
    },
    zip_safe=False,
)