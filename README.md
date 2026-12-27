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

**Sprint Config**

![Sprint Backlog](screenshots/q1_4.png)

**Active Sprint**

![Active Sprint](screenshots/q1_5.png)

### Final Sprint Board

![Final Sprint Board](screenshots/q1_6.png)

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

---

## Q4 - Docker Image



### Commands and code

**1. Build the first Docker image**

```bash
docker build -t hello-app:v1 .
```

**2. Run the application on port 5000**

```bash
docker run -d --name hello-app-v1 -p 5000:5000 hello-app:v1
```

**3. Verify the container and test the application**

```bash
docker ps
curl http://localhost:5000
```

**4. Modify the application**

Updated the default greeting in `app.py` to distinguish the second image version.

**5. Build the second Docker image**

```bash
docker build -t hello-app:v2 .
```

**6. Inspect Docker image history**

```bash
docker history hello-app:v2
```

**7. Authenticate, tag and push the image to Docker Hub**

```bash
docker login
docker tag hello-app:v2 vigneshvik/hello-app:v2
docker push vigneshvik/hello-app:v2
```

**Docker Hub Repository:**  
https://hub.docker.com/r/vigneshvik/hello-app



### Output

**Dockerfile**

![Dockerfile](screenshots/q4_1.png)

**Docker Ignore Configuration**

![Docker Ignore](screenshots/q4_2.png)

**Building hello-app:v1**

![Docker Image v1 Build](screenshots/q4_3.png)

**Running Container and Application Test**

![Docker Container and Curl Test](screenshots/q4_4.png)

**Building hello-app:v2 and Docker Layer Cache**

![Docker Image v2 Build and Cache](screenshots/q4_5.png)

**Docker Image History**

![Docker Image History](screenshots/q4_6.png)

**Pushing Image to Docker Hub**

![Docker Hub Push](screenshots/q4_7.png)

---

---

## Q5 - Docker Volume


### Commands and code

**1. Create and inspect a named volume**

```bash
docker volume create hello-data
docker volume inspect hello-data
```

**2. Run the application with the named volume**

```bash
docker run -d \
  --name hello-volume-test \
  -p 5001:5000 \
  -v hello-data:/data \
  hello-app:v2
```

**3. Call the application five times**

```bash
for i in {1..5}; do
    curl http://localhost:5001
done
```

**4. Remove the container**

```bash
docker rm -f hello-volume-test
```

**5. Start a new container using the same volume**

```bash
docker run -d \
  --name hello-volume-test-2 \
  -p 5001:5000 \
  -v hello-data:/data \
  hello-app:v2
```

**6. Verify data persistence**

```bash
docker ps
curl http://localhost:5001
```

**7. Test a bind mount**

Created a test file named `bind-mount-test.txt` on the host using Vim.

Run Python with the project directory mounted:

```bash
docker run --rm -it \
  -v "$(pwd)":/workspace \
  -w /workspace \
  python:3.12-slim sh
```

Inside the container:

```bash
cat bind-mount-test.txt
exit
```

### Output

![Named Volume Creation](screenshots/q5_1.png)

![Application with Named Volume](screenshots/q5_2.png)

![Data Persistence After Container Recreation](screenshots/q5_3.png)

![Named Volume Inspection](screenshots/q5_4.png)

![Bind Mount Verification](screenshots/q5_5.png)

### Explanation

**Difference Between Named Volumes and Bind Mounts**

| Named Volume | Bind Mount |
|---|---|
| Managed by Docker. | Uses a specific host filesystem path. |
| Stored in Docker-managed storage. | Uses files and directories from the host machine. |
| Suitable for persistent application data. | Suitable for sharing source code and configuration files. |
| Created using `docker volume create`. | Configured by specifying a host path and container path. |
| Example: `hello-data:/data` | Example: `$(pwd):/workspace` |

**Data Persistence:** A named volume stores application data independently of the container lifecycle. Recreating a container with the same volume allows the application to access its previously stored data.

---

---

## Q6 - Docker Network

### Commands and code

**1. Create a custom bridge network**

```bash
docker network create --driver bridge hello-net
docker network ls
docker network inspect hello-net
```

**2. Run the first container on the custom network**

```bash
docker run -d \
  --name web1 \
  --network hello-net \
  hello-app:v2
```

**3. Run the second container on the same network**

```bash
docker run -d \
  --name web2 \
  --network hello-net \
  hello-app:v2
```

**4. Test communication using Python urllib**

```bash
docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"
```

**5. Inspect the custom bridge network**

```bash
docker network inspect hello-net
```

**6. Recreate both containers on the default bridge network**

```bash
docker rm -f web1 web2

docker run -d \
  --name web1 \
  --network bridge \
  hello-app:v2

docker run -d \
  --name web2 \
  --network bridge \
  hello-app:v2
```

**7. Repeat the communication test**

```bash
docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"
```

### Output

**Custom Bridge Network Creation**

![Custom Bridge Network](screenshots/q6_1.png)

**Running web1 Container**

![web1 Container](screenshots/q6_2.png)

**Container-to-Container Communication**

![Container Communication](screenshots/q6_3.png)

**Network Inspection and Container IP Addresses**

![Network Inspection](screenshots/q6_4.png)

**Default Bridge Communication Test**

![Default Bridge Test](screenshots/q6_5.png)

### Explanation

**Difference Between Custom Bridge and Default Bridge Networks**

- **Custom Bridge Network:** Provides automatic DNS resolution, allowing containers to communicate using their container names.
- **Default Bridge Network:** Does not provide automatic container-name DNS resolution. Containers generally need to communicate using IP addresses.

**Container IP Addresses on hello-net**

| Container | IP Address |
|---|---|
| `web1` | `172.20.0.2` |
| `web2` | `172.20.0.3` |

**Communication Results**

- On `hello-net`, `web2` successfully accessed `web1` using `http://web1:5000`.
- On the default bridge network, the hostname `web1` failed to resolve, producing a `socket.gaierror`.

---

---

## Q7 - Docker Compose

### Commands and code

**1. Create the environment configuration**

Created `.env` with the greeting variable:

```env
GREETING=Hello from Docker Compose
```

**2. Create the Docker Compose configuration**

Created `docker-compose.yml` with the following configuration:

```yaml
services:
  web1:
    build: .
    ports:
      - "5000:5000"
    environment:
      GREETING: ${GREETING}
    volumes:
      - compose-data:/data
    networks:
      - compose-net
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:5000/').read()"]
      interval: 10s
      timeout: 3s
      retries: 3
      start_period: 5s

  web2:
    build: .
    ports:
      - "5003:5000"
    environment:
      GREETING: ${GREETING}
    volumes:
      - compose-data:/data
    networks:
      - compose-net
    depends_on:
      web1:
        condition: service_healthy

volumes:
  compose-data:

networks:
  compose-net:
    driver: bridge
```

**3. Validate the Compose configuration**

```bash
docker compose config
```

**4. Build and start the services**

```bash
docker compose up -d --build
```

**5. Check service status and logs**

```bash
docker compose ps
docker compose logs
```

**6. Test both services**

```bash
curl http://localhost:5000
curl http://localhost:5003
```

**7. Stop the services**

```bash
docker compose down
```

**8. Verify volume persistence**

```bash
docker volume ls
```

### Output

**Compose Services and Health Status**

![Compose Service Status](screenshots/q7_1.png)

**Container Logs and Application Responses**

![Compose Logs and Responses](screenshots/q7_2.png)

**Stopping Services and Preserving the Volume**

![Compose Shutdown and Volume](screenshots/q7_3.png)


---

---

## Q8 - Kubernetes on Minikube

### Commands and code

**1. Start Minikube using the Docker driver**

```bash
minikube start --driver=docker
```

**2. Check Minikube status**

```bash
minikube status
```

**3. Display cluster information**

```bash
kubectl cluster-info
```

**4. Display cluster nodes**

```bash
kubectl get nodes
```

**5. Display system pods**

```bash
kubectl get pods -A
```

**6. Create the capstone namespace**

```bash
kubectl create namespace capstone
kubectl get namespaces
```

**7. Load the application image into Minikube**

```bash
minikube image load hello-app:v2
minikube image ls | grep hello-app
```

### Output

**Minikube Startup and Status**

![Minikube Status](screenshots/q8_1.png)

**Cluster Information, Nodes and System Pods**

![Kubernetes Cluster Information](screenshots/q8_2.png)

**Capstone Namespace Creation**

![Capstone Namespace](screenshots/q8_3.png)

**Loading the Docker Image into Minikube**

![Minikube Docker Image](screenshots/q8_4.png)

### Explanation

**Roles of Kubernetes Components**

- **API Server:** Exposes the Kubernetes API and handles communication between cluster components and users.
- **Scheduler:** Assigns newly created pods to suitable nodes based on available resources and scheduling requirements.
- **etcd:** Stores the Kubernetes cluster's configuration and state data.
- **Kubelet:** Runs on each node and ensures that the containers described in pod specifications are running correctly.

---

---

## Q9 - Kubernetes Containers


### Commands and code

**1. Create and apply the Deployment**

Created `kubernetes/deployment.yaml` with:
- Two replicas of `hello-app:v2`.
- `imagePullPolicy: IfNotPresent`.
- CPU and memory requests and limits.
- Readiness and liveness probes configured on `/`.

```bash
kubectl apply -f kubernetes/deployment.yaml
kubectl get deployments -n capstone
kubectl get pods -n capstone
```

**2. Create and expose the NodePort Service**

Created `kubernetes/service.yaml` with Service type `NodePort`.

```bash
kubectl apply -f kubernetes/service.yaml
kubectl get services -n capstone
minikube service hello-app -n capstone --url
```

**3. Scale the Deployment to four replicas**

```bash
kubectl scale deployment hello-app --replicas=4 -n capstone
kubectl get deployments -n capstone
kubectl get pods -n capstone
```

**4. Delete a pod and verify automatic replacement**

```bash
kubectl delete pod hello-app-84bbfd79df-6br79 -n capstone
kubectl get pods -n capstone -w
```

**5. Build and load the updated application image**

Updated the application greeting for version `v3`.

```bash
docker build -t hello-app:v3 .
minikube image load hello-app:v3
```

**6. Perform a rolling update**

```bash
kubectl set image deployment/hello-app hello-app=hello-app:v3 -n capstone

kubectl rollout status deployment/hello-app -n capstone

kubectl rollout history deployment/hello-app -n capstone
```

**7. Roll back to the previous image version**

```bash
kubectl rollout undo deployment/hello-app -n capstone

kubectl rollout status deployment/hello-app -n capstone

kubectl rollout history deployment/hello-app -n capstone

kubectl get deployment hello-app -n capstone
kubectl get pods -n capstone
```

### Output

**Deployment Configuration**

![Deployment YAML](screenshots/q9_1.png)

**Deployment and Pod Status**

![Deployment and Pods](screenshots/q9_2.png)

**NodePort Service Configuration**

![NodePort Service](screenshots/q9_3.png)

**Scaling to Four Replicas**

![Scaling Deployment](screenshots/q9_5.png)

**Pod Deletion and Automatic Replacement**

![Pod Replacement](screenshots/q9_6.png)

**Rolling Update to v3**

![Rolling Update](screenshots/q9_7.png)

**Rollback to v2**

![Deployment Rollback](screenshots/q9_8.png)



---
---

## Q10 - Kubernetes Volume

### Commands and code

**1. Create a 1 Gi PersistentVolumeClaim**

Created `kubernetes/pvc.yaml` requesting 1 Gi of storage.

```bash
kubectl apply -f kubernetes/pvc.yaml
kubectl get pvc -n capstone
kubectl get pv
```

**2. Check the application user's UID and GID**

```bash
docker run --rm hello-app:v2 id
```


**3. Update the Deployment**

Updated `kubernetes/deployment.yaml` to:
- Scale the application to one replica.
- Mount `hello-data-pvc` at `/data`.
- Configure `fsGroup: 10001`.

```bash
kubectl apply -f kubernetes/deployment.yaml
kubectl rollout status deployment/hello-app -n capstone
kubectl get pods -n capstone
kubectl get pvc -n capstone
```

**4. Record the visit count before pod deletion**

```bash
kubectl exec deployment/hello-app -n capstone -- python -c "import urllib.request; print(urllib.request.urlopen('http://localhost:5000/').read().decode())"
```

**5. Delete the pod and verify persistence**

```bash
kubectl delete pod POD_NAME -n capstone

kubectl wait --for=condition=Ready pod \
  -l app=hello-app \
  -n capstone \
  --timeout=120s
```

Check the application after pod recreation:

```bash
kubectl exec deployment/hello-app -n capstone -- python -c "import urllib.request; print(urllib.request.urlopen('http://localhost:5000/').read().decode())"
```

**6. Create a ConfigMap**

Created `kubernetes/app-config.txt` using Vim.

```bash
kubectl create configmap app-config \
  --from-file=kubernetes/app-config.txt \
  -n capstone

kubectl get configmap app-config -n capstone
kubectl describe configmap app-config -n capstone
```

**7. Mount the ConfigMap as read-only**

Updated `kubernetes/deployment.yaml` to mount the ConfigMap at `/config` with `readOnly: true`.

```bash
kubectl apply -f kubernetes/deployment.yaml
kubectl rollout status deployment/hello-app -n capstone
```

Verify the mounted file:

```bash
kubectl exec deployment/hello-app -n capstone -- cat /config/app-config.txt
```

Verify read-only access:

```bash
kubectl exec deployment/hello-app -n capstone -- touch /config/test.txt
```

### Output

**PersistentVolumeClaim Creation**

![PVC Creation](screenshots/q10_1.png)

**PersistentVolume and PVC Bound Status**

![PV and PVC Status](screenshots/q10_2.png)

**Deployment with Persistent Volume Mounted at /data**

![Deployment PVC Mount](screenshots/q10_3.png)

**Application Visit Count Before Pod Deletion**

![Visit Count Before Deletion](screenshots/q10_4.png)

**Application Visit Count After Pod Recreation**

![Visit Count After Recreation](screenshots/q10_5.png)

**ConfigMap Creation and Inspection**

![ConfigMap](screenshots/q10_6.png)

**Read-only ConfigMap Mount at /config**

![Read-only ConfigMap Mount](screenshots/q10_7.png)

### Explanation

**Difference Between emptyDir and PersistentVolumeClaim**

- **emptyDir:** A temporary volume created when a pod is assigned to a node. Its data is deleted when the pod is removed.
- **PersistentVolumeClaim:** Requests persistent storage from Kubernetes. The data remains available across pod deletion and recreation as long as the underlying PersistentVolume is retained.

**Persistent Storage:** The application stores its visit counter in `/data`, which is backed by the `hello-data-pvc` claim. The replacement pod can access the previously stored data.

**ConfigMap:** A ConfigMap stores configuration data as key-value pairs or files. It can be mounted inside a container to provide configuration without rebuilding the Docker image.

**Read-only Mount:** The ConfigMap is mounted at `/config` with `readOnly: true`, allowing the application to read the configuration file but preventing modifications.

---

---

## Q11 - Ansible Playbook

### Commands and code

**1. Create the inventory**

Created `ansible/inventory.ini` targeting localhost with a local connection.

```ini
[local]
localhost ansible_connection=local
```

**2. Validate the playbook**

```bash
ansible-playbook -i ansible/inventory.ini ansible/deploy.yml --syntax-check
```

**3. Execute the playbook**

```bash
ansible-playbook -i ansible/inventory.ini ansible/deploy.yml -K
```

**4. Verify the deployed application**

```bash
docker ps
curl http://localhost:5002
```

**5. Execute the playbook again to test idempotency**

```bash
ansible-playbook -i ansible/inventory.ini ansible/deploy.yml -K
```

### Output

**Ansible Inventory and Ping Test**

![Ansible Inventory](screenshots/q11_1.png)

**Ansible Deployment Playbook**

![Ansible Playbook](screenshots/q11_2.png)

**First Playbook Execution**

![First Ansible Execution](screenshots/q11_3.png)

**Running Container and Application Response**

![Application Verification](screenshots/q11_4.png)

**Second Playbook Execution and Idempotency**

![Ansible Idempotency](screenshots/q11_5.png)

---

---

## Q12 - Jenkins CI/CD Pipeline

### Commands and code

**1. Install Java and Python virtual environment support**

```bash
sudo apt update
sudo apt install -y openjdk-25-jre-headless python3-venv
```

**2. Start Jenkins**

```bash
sudo systemctl enable --now jenkins
sudo systemctl status jenkins
```

Jenkins dashboard: `http://localhost:8080`

**3. Create the application test**

Created `test_app.py` to test the Flask `/` route using a temporary `DATA_DIR`.

**4. Configure the Jenkins pipeline**

Created a declarative `Jenkinsfile` with five stages:

- Checkout
- Setup
- Test
- Deploy
- Verify

**5. Run the application test locally**

```bash
python3 -m venv .venv

.venv/bin/pip install -r requirements.txt pytest

.venv/bin/pytest -v
```

**6. Configure the Jenkins Pipeline job**

Configured the Pipeline job to retrieve the `Jenkinsfile` from GitHub.

Repository URL:

```text
https://github.com/Vignesh-vik/Devops_capstone.git
```

Branch: `main`

Script Path: `Jenkinsfile`

**7. Execute the Jenkins pipeline**

Triggered the pipeline using the Jenkins dashboard's **Build Now** option.

**8. Verify the deployed application**

```bash
curl http://localhost:5001
```

**9. Update the application greeting**

Changed the default greeting in `app.py` to:

```python
greeting = os.getenv("GREETING", "Hello from Jenkins Build 2")
```

Committed and pushed the updated application:

```bash
git add app.py
git commit -m "feat(jenkins): update greeting for second pipeline run [HD-7]"
git push origin main
```

**10. Execute the pipeline again**

Triggered the second Jenkins build and verified the updated application response.

### Output

**Jenkins Dashboard**

![Jenkins Dashboard](screenshots/q12_1.png)

**Jenkinsfile and Application Test**

![Jenkinsfile and Test](screenshots/q12_2.png)

**Jenkins Pipeline Configuration**

![Pipeline Configuration](screenshots/q12_3.png)

**First Jenkins Build and Stage View**

![Jenkins Stage View](screenshots/q12_4.png)

**First Build Console Output**

![Jenkins Console Output](screenshots/q12_5.png)

**First Application Deployment**

![Application Response](screenshots/q12_6.png)

**Second Jenkins Build**

![Second Pipeline Build](screenshots/q12_7.png)

**Updated Application Response**

![Updated Application](screenshots/q12_8.png)


---
