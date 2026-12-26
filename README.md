# DevOps Capstone Project

## By Vignesh S

## PDA - Batch 4

## Date: 26.12.2026

---

# Initial Configuration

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

# Q1 - Jira Project Management

- Created Hello DevOps Scrum project.
- Created Epic: Deploy Python hello app.
- Created six stories covering Docker, Docker Compose, Kubernetes deployment, Kubernetes storage, Ansible, and Jenkins.
- Added descriptions, acceptance criteria, priorities, and story points.
- Created and started HD Sprint 1.

### Jira Project and Epic

![Jira Project](screenshots/q1_1.png)

### Jira Stories

![Jira Stories](screenshots/q1_2.png)

### Story Configuration

![Story Configuration](screenshots/q1_3.png)

### Sprint Backlog

![Sprint Backlog](screenshots/q1_4.png)

### Active Sprint

![Active Sprint](screenshots/q1_5.png)

---

## Q2 - Docker Basics

### Objective
To understand Docker fundamentals, run an Nginx container, inspect its configuration, and manage its lifecycle.

### Implementation

- Checked Docker version and system information.
- Pulled and ran the `nginx:alpine` image.
- Created a container named `web-test` and mapped host port `8081` to container port `80`.
- Listed containers using `docker ps -a`.
- Viewed container logs using `docker logs`.
- Opened an interactive shell using `docker exec`.
- Inspected the container IP address using `docker inspect`.
- Stopped, restarted, and removed the container.

### Screenshots

![Docker Version and System Information](screenshots/q2_1.png)

![Nginx Container Running](screenshots/q2_2.png)

![Container List and Logs](screenshots/q2_3.png)

![Container Stop, Restart and Removal](screenshots/q2_4.png)

### Difference Between Docker Image and Container

- **Docker Image:** A read-only template containing the application, runtime, dependencies, and configuration required to create a container.
- **Docker Container:** A running or stopped instance of a Docker image. It provides an isolated environment in which the application executes.

