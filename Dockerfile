FROM n8nio/n8n:latest

USER root

RUN apk add --no-cache python3 py3-pip build-base

RUN python3 -m venv /home/node/.venv

COPY requirements.txt /tmp/requirements.txt
RUN /home/node/.venv/bin/pip install -r /tmp/requirements.txt

USER node

ENV PATH="/home/node/.venv/bin:$PATH"
