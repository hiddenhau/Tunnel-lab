from flask import Flask, request
import socket

app = Flask(__name__)

FLAG = "FLAG{y0u_pivot3d_thr0ugh_3_h0ps_gg}"

@app.route('/')
def index():
    hostname = socket.gethostname()
    client_ip = request.remote_addr
    return f"""
<html><body style="font-family:monospace;background:#111;color:#0f0;padding:40px">
<h1>[ TARGET SERVER ]</h1>
<pre>
Hostname : {hostname}
Your IP  : {client_ip}
Network  : 10.10.3.0/24 (isolated)
</pre>
<p>You reached the target. Retrieve the flag:</p>
<a href="/flag" style="color:#ff0">/flag</a>
</body></html>
"""

@app.route('/flag')
def flag():
    return f"""
<html><body style="font-family:monospace;background:#111;color:#0f0;padding:40px">
<h1>*** FLAG ***</h1>
<pre style="color:#ff0;font-size:1.5em">{FLAG}</pre>
<p style="color:#aaa">You successfully pivoted through 3 hops to reach this isolated target.</p>
</body></html>
"""

@app.route('/info')
def info():
    return {
        "hostname": socket.gethostname(),
        "ip": "10.10.3.20",
        "network": "net3 - 10.10.3.0/24",
        "reachable_from": "10.10.3.10 (pivot2) only",
        "flag": FLAG
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)
