from setuptools import setup, find_packages

setup(
    name="tensor-console-149",
    version="0.1.0",
    description="Skills for the Gemini API, SDK and model/agent interactions",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[],
    entry_points={
        "console_scripts": [
            "tensor-console=gemini_skills.cli.console:main",
        ],
    },
)
