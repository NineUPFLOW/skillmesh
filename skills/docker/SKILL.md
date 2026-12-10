---
name: docker
description: Run Docker commands within a container environment, including starting the Docker daemon and managing containers. Use when building, running, or managing Docker containers and images.
license: MIT
triggers: [docker, container]
metadata:
  origin: upstream
  source: OpenHands/extensions
  source_path: skills/docker/SKILL.md
  source_commit: c40a36f7ee8e11f5ad6b3011356b895a2b1d25f8
  source_url: "https://github.com/OpenHands/extensions/tree/c40a36f7ee8e11f5ad6b3011356b895a2b1d25f8/skills/docker"
  upstream_name: docker
  upstream_license: MIT
  attribution: OpenHands
  tier: core
  synced_at: "2026-12-10T05:41:27Z"
  upstream_tags: docker, container
---

# Docker Usage Guide

## Starting Docker in Container Environments

Please check if docker is already installed. If so, to start Docker in a container environment:

```bash
# Start Docker daemon in the background
sudo dockerd > /tmp/docker.log 2>&1 &

# Wait for Docker to initialize
sleep 5
```

On Windows, start Docker Desktop or the Docker service instead of running `sudo dockerd`; then run Docker commands from PowerShell without `sudo`.

## Verifying Docker Installation

To verify Docker is working correctly, run the hello-world container:

```bash
sudo docker run hello-world
```

PowerShell equivalent after Docker Desktop is running: `docker run hello-world`.
