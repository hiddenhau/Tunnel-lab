FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    openssh-client \
    net-tools \
    iputils-ping \
    iproute2 \
    python3 \
    python3-pip \
    curl \
    wget \
    nmap \
    netcat-openbsd \
    socat \
    proxychains4 \
    sshuttle \
    vim \
    && apt-get clean

# Chisel binary từ GitHub releases
RUN CHISEL_VER=$(curl -s https://api.github.com/repos/jpillora/chisel/releases/latest | grep '"tag_name"' | cut -d'"' -f4 | tr -d 'v') \
    && wget -q "https://github.com/jpillora/chisel/releases/latest/download/chisel_${CHISEL_VER}_linux_amd64.gz" \
       -O /tmp/chisel.gz \
    && gunzip /tmp/chisel.gz \
    && mv /tmp/chisel /usr/local/bin/chisel \
    && chmod +x /usr/local/bin/chisel

# Ligolo-ng (proxy + agent) từ GitHub releases
RUN LIG_VER=$(curl -s https://api.github.com/repos/nicocha30/ligolo-ng/releases/latest | grep '"tag_name"' | cut -d'"' -f4 | tr -d 'v') \
    && wget -q "https://github.com/nicocha30/ligolo-ng/releases/download/v${LIG_VER}/ligolo-ng_proxy_${LIG_VER}_linux_amd64.tar.gz" -O /tmp/proxy.tar.gz \
    && wget -q "https://github.com/nicocha30/ligolo-ng/releases/download/v${LIG_VER}/ligolo-ng_agent_${LIG_VER}_linux_amd64.tar.gz" -O /tmp/agent.tar.gz \
    && tar xzf /tmp/proxy.tar.gz -C /tmp && tar xzf /tmp/agent.tar.gz -C /tmp \
    && mv /tmp/proxy /usr/local/bin/ligolo-proxy && mv /tmp/agent /usr/local/bin/ligolo-agent \
    && chmod +x /usr/local/bin/ligolo-proxy /usr/local/bin/ligolo-agent

# proxychains config
COPY proxychains4.conf /etc/proxychains4.conf

# SSH key cho attacker (không cần password)
RUN mkdir -p /root/.ssh && ssh-keygen -t rsa -b 2048 -f /root/.ssh/id_rsa -N ""

CMD ["/bin/bash"]
