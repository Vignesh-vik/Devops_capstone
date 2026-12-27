pipeline {
    agent any

    environment {
        DATA_DIR = '/var/lib/jenkins/hello-app-data'
        APP_PORT = '5001'
        PID_FILE = '/var/lib/jenkins/hello-app.pid'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install -r requirements.txt pytest'
            }
        }

        stage('Test') {
            steps {
                sh '.venv/bin/pytest -v'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    mkdir -p "$DATA_DIR"

                    if [ -f "$PID_FILE" ]; then
                        kill "$(cat "$PID_FILE")" 2>/dev/null || true
                    fi

                    nohup env \
                        DATA_DIR="$DATA_DIR" \
                        JENKINS_NODE_COOKIE=dontKillMe \
                        .venv/bin/flask --app app run --port="$APP_PORT" \
                        > /var/lib/jenkins/hello-app.log 2>&1 &

                    echo $! > "$PID_FILE"
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    healthy=0

                    for i in $(seq 1 15); do
                        if curl -fsS "http://127.0.0.1:$APP_PORT"; then
                            healthy=1
                            break
                        fi
                        sleep 2
                    done

                    test "$healthy" -eq 1

                    mkdir -p archive
                    cp app.py requirements.txt Dockerfile archive/
                    echo "$BUILD_NUMBER" > archive/version.txt
                '''

                archiveArtifacts artifacts: 'archive/**', fingerprint: true
            }
        }
    }
}
