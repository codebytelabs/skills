"""
Legacy setup script (for older pip versions). Prefer `pyproject.toml`.
"""
from setuptools import setup, find_packages

setup(
    name="kronos-financial-analyzer",
    version="0.2.0",
    description="Kronos Financial Analyzer - Deep learning price prediction skill for OpenClaw",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="Kronos Team",
    python_requires=">=3.9",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "pandas>=1.5.0",
        "numpy>=1.20.0",
        "torch>=2.0.0",
        "safetensors>=0.4.0",
        "ccxt>=4.0.0",
        "yfinance>=0.2.0",
    ],
    extras_require={
        "chart": ["matplotlib>=3.0.0"],
        "akshare": ["akshare>=1.0.0"],
        "dev": ["pytest", "black", "flake8", "mypy"],
    },
    entry_points={
        "console_scripts": ["kronos-predict = kronos_financial_analyzer.predict:main"],
        # OpenClaw skill discovery (if needed)
        "openclaw.skills": [
            "kronos = kronos_financial_analyzer.predict:main",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Topic :: Office/Business :: Financial :: Investment",
    ],
)