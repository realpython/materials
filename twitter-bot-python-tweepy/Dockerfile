FROM python:3.15-slim

COPY bots/config.py /bots/
COPY bots/likerepost.py /bots/
COPY requirements.txt /tmp
RUN python -m pip install -r /tmp/requirements.txt

WORKDIR /bots
CMD ["python", "likerepost.py"]
