from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import subprocess

class AlertHandler(BaseHTTPRequestHandler):

    def do_POST(self):
        if self.path != "/alert":
            self.send_response(404)
            self.end_headers()
            return

        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length))

        alerts = data.get("alerts", [])
        should_recover = any(
            alert.get("labels", {}).get("alertname") == "TaskManagerDown"
            and alert.get("status") == "firing"
            for alert in alerts
        )

        if should_recover:
            result = subprocess.run(
                [
                    "ansible-playbook",
                    "-i", "/home/ec2-user/self-healing-project/inventory/hosts",
                    "/home/ec2-user/self-healing-project/playbooks/recover-container.yml"
                ],
                capture_output=True,
                text=True
            )
            print(result.stdout, flush=True)
            print(result.stderr, flush=True)

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Webhook received")

server = HTTPServer(("0.0.0.0", 5001), AlertHandler)
print("Ansible webhook receiver listening on port 5001", flush=True)
server.serve_forever()
