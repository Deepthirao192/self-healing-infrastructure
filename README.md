# Self-Healing Infrastructure using Prometheus, Alertmanager and Ansible

## 1. Project Overview

This project implements a self-healing infrastructure system that automatically detects application failures and recovers the application using Ansible.

Prometheus monitors application availability using Blackbox Exporter. When the application becomes unavailable, Prometheus generates an alert, Alertmanager forwards it to a Python webhook, and the webhook triggers an Ansible playbook to restart the stopped Docker container.

## 2. Objectives

- Monitor application availability.
- Detect application failures automatically.
- Generate alerts when the application is unavailable.
- Trigger automated recovery using Ansible.
- Reduce manual intervention during application failures.

## 3. Tools and Technologies

- AWS EC2 – Hosting environment
- Docker – Containerization
- Prometheus – Monitoring and alerting
- Blackbox Exporter – HTTP availability monitoring
- Alertmanager – Alert handling and routing
- Ansible – Automated recovery
- Python – Webhook receiver
- Linux – Operating system and command-line environment

## 4. Architecture and Workflow

1. The Task Manager application runs inside a Docker container.
2. Blackbox Exporter checks the application's HTTP availability.
3. Prometheus collects monitoring metrics every 15 seconds.
4. If the application remains unavailable for 30 seconds, Prometheus triggers an alert.
5. Alertmanager forwards the alert to the Python webhook receiver.
6. The webhook executes the Ansible recovery playbook.
7. Ansible checks the container status and starts it if stopped.

## 5. Project Structure

```text
self-healing-project/
├── alertmanager/
│   └── alertmanager.yml
├── blackbox/
│   └── blackbox.yml
├── inventory/
│   └── hosts
├── playbooks/
│   ├── check-container.yml
│   └── recover-container.yml
├── prometheus/
│   ├── prometheus.yml
│   └── rules/
│       └── alerts.yml
└── scripts/
    └── alert_webhook.py
```

## 6. Implementation

- Configured Blackbox Exporter to monitor the Task Manager application's HTTP endpoint.
- Configured Prometheus to scrape Blackbox Exporter metrics.
- Created an alert rule named `TaskManagerDown`.
- Configured Alertmanager to forward firing alerts to the Python webhook.
- Developed a Python HTTP webhook receiver using Python's standard library.
- Created an Ansible playbook to restart the Docker container when it is stopped.

## 7. Testing and Results

Simulated an application failure by manually stopping the Task Manager Docker container.

Observed the following:

- Prometheus detected the application failure.
- Alertmanager forwarded the alert.
- Python webhook received the alert successfully.
- Ansible executed the recovery playbook.
- The Docker container was automatically restarted.

The recovery playbook completed successfully with `failed=0`.

## 8. Conclusion

This project demonstrates automated application monitoring, alert handling and container recovery using Prometheus, Alertmanager, Python and Ansible.

It helped develop practical skills in Linux, Docker, monitoring, alert management and infrastructure automation.
