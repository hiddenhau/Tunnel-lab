FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    net-tools \
    iputils-ping \
    iproute2 \
    python3 \
    python3-flask \
    netcat-openbsd \
    curl \
    vim \
    && apt-get clean

COPY app.py /app/app.py

WORKDIR /app

EXPOSE 8080

CMD ["python3", "app.py"]
