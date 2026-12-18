# Run Python Versions in Docker: How to Try the Latest Python Release

Supporting materials for the Real Python tutorial [Run Python Versions in Docker: How to Try the Latest Python Release](https://realpython.com/python-versions-docker/).

## Setup

Install [Docker](https://docs.docker.com/get-started/get-docker/). The examples were tested with Docker 29.10.1. The Python Dockerfiles use the `python:3.15-slim` image and pin `parse==1.22.4` and `realpython-reader==1.1.4`.

## Usage

Each folder contains a `Dockerfile` from one section of the tutorial:

- [`cowsay/`](cowsay/): A first Dockerfile that runs `cowsay`.
- [`repl/`](repl/): A Python image with `parse` and `realpython-reader` installed.
- [`venv/`](venv/): The same image, with the packages installed into a virtual environment.
- [`headlines/`](headlines/): An image that copies `headlines.py` into the container and runs it.

To build and run an example, change into its folder and use `docker build` and `docker run`:

```console
$ cd cowsay/
$ docker build -t cowsay .
$ docker run --rm cowsay
```

```console
$ cd repl/
$ docker build -t rp .
$ docker run -it --rm rp
$ docker run --rm rp realpython
```

```console
$ cd headlines/
$ docker run --rm -v "$PWD":/app rp python /app/headlines.py
$ docker build -t rp .
$ docker run --rm rp
```

To try the latest development version of Python, run the `python:3.16-rc` image or the core developers' image:

```console
$ docker run -it --rm python:3.16-rc
$ docker run -it --rm registry.gitlab.com/python-devs/ci-images:active
```
