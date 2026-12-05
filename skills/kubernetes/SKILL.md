---
name: kubernetes
description: Set up and manage local Kubernetes clusters using KIND (Kubernetes IN Docker). Use when testing Kubernetes applications locally or developing cloud-native workloads.
license: MIT
triggers: [kubernetes, k8s, kube]
metadata:
  origin: upstream
  source: OpenHands/extensions
  source_path: skills/kubernetes/SKILL.md
  source_commit: 133cb242f74f61bc1c631aa8f251a2f9d5cc0836
  source_url: "https://github.com/OpenHands/extensions/tree/133cb242f74f61bc1c631aa8f251a2f9d5cc0836/skills/kubernetes"
  upstream_name: kubernetes
  upstream_license: MIT
  attribution: OpenHands
  tier: core
  synced_at: "2026-12-05T11:44:57Z"
  upstream_tags: kubernetes, k8s, kube
---

# Kubernetes Local Development with KIND

## KIND Installation and Setup

KIND (Kubernetes IN Docker) is a tool for running local Kubernetes clusters using Docker containers as nodes. It's designed for testing Kubernetes applications locally.

IMPORTANT: Before you proceed with installation, make sure you have docker installed locally.
Windows PowerShell equivalents for installing KIND and kubectl are in `references/windows.md`.

### Installation

To install KIND on a Debian/Ubuntu system:

```bash
# Download KIND binary
curl -Lo ./kind https://kind.sigs.k8s.io/dl/v0.22.0/kind-linux-amd64
# Make it executable
chmod +x ./kind
# Move to a directory in your PATH
sudo mv ./kind /usr/local/bin/
```

To install kubectl:

```bash
# Download kubectl
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
# Make it executable
chmod +x kubectl
# Move to a directory in your PATH
sudo mv ./kubectl /usr/local/bin/
```

### Creating a Cluster

Create a basic KIND cluster:

```bash
kind create cluster
```
