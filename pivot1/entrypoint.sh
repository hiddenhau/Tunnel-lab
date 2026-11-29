#!/bin/bash
sysctl -w net.ipv4.ip_forward=1 2>/dev/null || true

# Start Flask app local-only port 8080
python3 /app/app.py &

# Start SSH foreground
exec /usr/sbin/sshd -D
