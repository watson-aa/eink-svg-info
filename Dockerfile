FROM python:3-bullseye

WORKDIR /app

RUN apt update
RUN apt install librsvg2-bin pngcrush

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .
