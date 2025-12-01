from setuptools import setup, find_packages

setup(
    name="wuxia-cultivation-creator",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[],
    entry_points={
        'console_scripts': [
            'wuxia-creator=wuxia_creator.cli:main',
        ],
    },
    python_requires='>=3.8',
)
