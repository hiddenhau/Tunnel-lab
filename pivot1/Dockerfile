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

# Enable IP forwarding
RUN echo "net.ipv4.ip_forward=1" >> /etc/sysctl.conf

RUN mkdir -p /var/run/sshd /root/.ssh

# Password: pivot1pass
RUN echo 'root:pivot1pass' | chpasswd

COPY sshd_config /etc/ssh/sshd_config

# Authorized keys được inject qua entrypoint
COPY entrypoint.sh /entrypoint.sh
COPY app.py /app/app.py
RUN chmod +x /entrypoint.sh

EXPOSE 22

CMD ["/entrypoint.sh"]
