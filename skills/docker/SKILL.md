---
name: docker
description: Run Docker commands within a container environment, including starting the Docker daemon and managing containers. Use when building, running, or managing Docker containers and images.
license: MIT
triggers: [docker, container]
metadata:
  origin: upstream
  source: OpenHands/extensions
  source_path: skills/docker/SKILL.md
  source_commit: dbc9ea7d5809949c93b4d8eae2fb07fe1bcb981a
  source_url: "https://github.com/OpenHands/extensions/tree/dbc9ea7d5809949c93b4d8eae2fb07fe1bcb981a/skills/docker"
  upstream_name: docker
  upstream_license: MIT
  attribution: OpenHands
  tier: core
  synced_at: "2026-12-13T17:24:38Z"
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
