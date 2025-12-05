FROM python:3.14

LABEL version="v1.0.0" \
    maintainer="Harald van der Laan <harald@familievdlaan.nl>"

RUN mkdir /app
WORKDIR /app
ADD . / ./

RUN rm -rf /app/instance \
    && pip install -r /app/requirements.txt

CMD ["python3", "server.py"] 