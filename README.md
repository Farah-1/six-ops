# SixOps: AI-Driven Cloud Cost Optimization

## 🚀 Overview
SixOps is a Kubernetes-based platform that automates cloud resource optimization using AI/ML, 
providing real-time cost analysis and automated remediation.

## 👥 Team Structure
- **Eng 1karen :** CPU Optimization
- **Eng 2 farah :** Memory Optimization
- **Eng 3 marwa :** HPA/Replica Optimization
- **Eng 4 hoda:** Idle Resources Detection
- **Eng 5 nour:** Storage/Log Archiving
- **Eng 6:anomaly ** Cost Anomaly & Alerting

## 🛠 Tech Stack
- **Kubernetes:** Orchestration
- **Prometheus/Grafana:** Monitoring
- **Ansible:** Automation
- **LocalStack:** Cloud emulation
- **Python/RAG:** AI Decision Engine

## 🏗 Setup
1. `kind create cluster --name six-ops-cluster`
2. `docker compose up -d` (in localstack folder)
3. `kubectl apply -f k8s/base/`
