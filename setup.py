import os
import pathlib
from setuptools import setup, find_packages


DIST_NAME = "wanderer-kada"
PKG_NAME = "wanderer"
VERSION = "0.1.2"
EXTRAS = {}


HERE = pathlib.Path(__file__).resolve().parent


def _read_file(fname):
    with (HERE / fname).open(encoding="utf-8") as fp:
        return fp.read()


def _read_install_requires():
    with (HERE / "requirements.txt").open() as fp:
        return [
            line.strip()
            for line in fp
            if line.strip() and not line.strip().startswith("#")
        ]


def _fill_extras(extras):
    if extras:
        extras["all"] = list(set([item for group in extras.values() for item in group]))
    return extras


setup(
    name=DIST_NAME,
    version=VERSION,
    description="Wanderer: An Open-Ended Embodied Agent with Large Language Models",
    long_description=_read_file("README.md"),
    long_description_content_type="text/markdown",
    author="orewamash",
    url="https://github.com/orewamash/Wanderer",
    keywords=[
        "Open-Ended Learning",
        "Lifelong Learning",
        "Embodied Agents",
        "Large Language Models",
        "Minecraft",
    ],
    license="MIT License",
    packages=find_packages(include=[PKG_NAME, f"{PKG_NAME}.*"]),
    include_package_data=True,
    exclude_package_data={
        PKG_NAME: [
            "env/mineflayer/node_modules/**/*",
            "env/mineflayer/**/node_modules/**/*",
            "env/mineflayer/mineflayer-collectblock/node_modules/**/*",
        ],
    },
    zip_safe=False,
    install_requires=_read_install_requires(),
    extras_require=_fill_extras(EXTRAS),
    entry_points={
        "console_scripts": [
            "wanderer-install=wanderer.install_cli:main",
        ],
    },
    python_requires=">=3.9",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Environment :: Console",
        "Programming Language :: Python :: 3.9",
        "License :: OSI Approved :: MIT License",
        "Intended Audience :: Science/Research",
    ],
)
