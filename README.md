# DevOps Capstone Project

## By Vignesh S

## PDA - Batch 4

## Date: 26.12.2026

---

## Initial Configuration

- Created GitHub repository.
- Initialized local Git repository.
- Configured GitHub remote.
- Created screenshots directory.
- Created initial commit and pushed to GitHub.

### Git Initialization

![Git Initialization](screenshots/git_init.png)

### Initial Commit

![Initial Commit](screenshots/git_initalcommit.png)

---

## Q1 - Jira Project Management

### Screenshots

**Jira Project and Epic**

![Jira Project](screenshots/q1_1.png)

**Jira Stories**

![Jira Stories](screenshots/q1_2.png)

**Story Configuration**

![Story Configuration](screenshots/q1_3.png)

**Sprint Backlog**

![Sprint Backlog](screenshots/q1_4.png)

**Active Sprint**

![Active Sprint](screenshots/q1_5.png)

---

## Q2 - Docker Basics

### Objective

To understand Docker fundamentals, run an Nginx container, inspect its configuration, and manage its lifecycle.


### Commands Used

**1. Check Docker installation and system information**

```bash
docker --version
docker info
```

**2. Create and run the Nginx container**

```bash
docker run -d --name web-test -p 8081:80 nginx:alpine
```

**3. List containers**

```bash
docker ps -a
```

**4. Access the Nginx web server**

```bash
curl http://localhost:8081
```

The Nginx default welcome page was returned successfully.

**5. View container logs**

```bash
docker logs web-test
```

**6. Access the container shell**

```bash
docker exec -it web-test sh
```

Inside the container:

```bash
hostname
cat /etc/os-release
exit
```

**7. Inspect the container IP address**

```bash
docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' web-test
```

**8. Manage the container lifecycle**

```bash
docker stop web-test
docker start web-test
docker rm -f web-test
```


### Screenshots

**Docker Version and System Information**

![Docker Version and System Information](screenshots/q2_1.png)

**Nginx Container Running**

![Nginx Container Running](screenshots/q2_2.png)

**Container List and Logs**

![Container List and Logs](screenshots/q2_3.png)

**Container Stop, Restart and Removal**

![Container Stop, Restart and Removal](screenshots/q2_4.png)

### Difference Between Docker Image and Container

- **Docker Image:** A read-only template containing the application, runtime, dependencies, and configuration required to create a container.
- **Docker Container:** A running or stopped instance of a Docker image. It provides an isolated environment in which the application executes.

---

## Q3 - Docker Pull

### Objective

To understand Docker image management by pulling images, comparing image sizes, inspecting image digests, and pulling images using specific digests.


**1. Pull the required Docker images**

```bash
docker pull python:3.12-slim
docker pull nginx:alpine
docker pull python:3.12
```

**2. Compare Python image sizes**

```bash
docker images python
```


The `python:3.12-slim` image is significantly smaller than the full Python image.

**3. Inspect image digests**

```bash
docker images --digests
```

This command displays the repository digest associated with each local image.

**4. Pull an image using its SHA256 digest**

```bash
docker pull python@sha256:df5f432edededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
```



The image was successfully verified using its SHA256 digest.

### Screenshots

**Docker Image Pull**

![Docker Image Pull](screenshots/q3_1.png)

**Python Image Size Comparison**

![Python Image Size Comparison](screenshots/q3_2.png)

**Docker Image Digest and Digest-Based Pull**

![Docker Image Digest](screenshots/q3_3.png)

### Why Using the Latest Tag in Production Is Risky

- The `latest` tag is mutable and can point to different image versions over time.
- New updates may introduce unexpected changes or compatibility issues.
- Using specific version tags or image digests helps ensure predictable and reproducible deployments.

---
