FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    openssh-server \
    openssh-client \
    net-tools \
    iputils-ping \
    iproute2 \
    python3 \
    python3-flask \
    netcat-openbsd \
    socat \
    curl \
    wget \
    vim \
    && apt-get clean

RUN echo "net.ipv4.ip_forward=1" >> /etc/sysctl.conf

RUN mkdir -p /var/run/sshd /root/.ssh

# Password: pivot2pass
RUN echo 'root:pivot2pass' | chpasswd

COPY sshd_config /etc/ssh/sshd_config

COPY entrypoint.sh /entrypoint.sh
COPY app.py /app/app.py
RUN chmod +x /entrypoint.sh

EXPOSE 22 8080

CMD ["/entrypoint.sh"]
