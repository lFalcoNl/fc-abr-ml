FROM python:3.11-slim-bookworm

ENV PYTHONUNBUFFERED=1
ENV PIP_NO_CACHE_DIR=1
ENV TZ=UTC
ENV DEBIAN_FRONTEND=noninteractive

WORKDIR /app

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        -o Dpkg::Options::=--force-confdef \
        -o Dpkg::Options::=--force-confold \
        ca-certificates \
        curl \
        git && \
    rm -rf /var/lib/apt/lists/*

COPY ml/requirements.txt /tmp/ml-requirements.txt

RUN python -m pip install --upgrade pip && \
    python -m pip install -r /tmp/ml-requirements.txt

COPY . .

WORKDIR /app/ml

CMD ["python", "--version"]
