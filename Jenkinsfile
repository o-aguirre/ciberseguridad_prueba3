pipeline {
    agent any 
    stages {
        stage('Build') {
            steps {
                echo "Etapa 1: BUILD"
                echo "Verificando el codigo fuente"
                sh 'python3 -m py_compile hello.py'
            }
        }
        stage('Test'){
            steps{
                echo "Etapa 2: TEST"
                echo "Ejecutando pruebas unitarias"
                sh 'python3 -m unittest discover -v'
                
            }
        }
        stage('Deploy'){
            steps{
                echo "Etapa 3: DEPLOY"
                echo "Desplegando aplicacion de prueba"
                sh '''
                    mkdir -p despliegue 
                    cp hello.py /despliegue
                    python3 despliegue/hello.py
                '''
            }
        }
    }
    post {
        success {
            echo "Pipeline completado correctamente"
        }
        failure {
            echo "Error en la ejecucion del pipeline"
        }
    }
}
