from setuptools import setup, find_packages

setup(
    name="bms_pylon_16s",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pyserial>=3.5",
    ],
    author="Arees Moonawar",
    author_email="areesmoon@gmail.com",  # Ganti/sesuaikan kalau ada email khusus
    description="Python library to read SG Power 16S / Pylontech protocol BMS via RS485",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/areesmoon/bms-pylon-16s",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.12",
)