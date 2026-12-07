FROM python:3.15-slim
WORKDIR /usr/src/app
RUN python -m pip install \
        parse==1.22.4 \
        realpython-reader==1.1.4
COPY headlines.py .
CMD ["python", "headlines.py"]
