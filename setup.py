#!/usr/bin/env python3
"""Setup para mando - Asistente de comandos multi-plataforma."""

from setuptools import setup

with open("requirements.txt", "r", encoding="utf-8") as f:
    requirements = [line.strip() for line in f if line.strip() and not line.startswith("#")]

setup(
    name="mando",
    version="1.0.0",
    description="Asistente de comandos multi-plataforma con IA",
    author="Fabio Cotes Zuleta",
    author_email="fabiocotesmd@gmail.com",
    url="https://github.com/fabiocotesmd/mando",
    py_modules=["mando"],
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "mando=mando:main",
        ],
    },
    python_requires=">=3.7",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Operating System :: OS Independent",
    ],
)
