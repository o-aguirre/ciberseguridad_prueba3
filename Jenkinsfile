pipeline {
  agent any
  stages {
    stage('Build') {
      steps {
        echo 'ETAPA 1: BUILD'
        echo 'Verificando el codigo fuente'
        sh 'python3 -m py_compile hello.py app.py'
      }
    }
    stage('Test') {
      steps {
        echo 'ETAPA 2: TEST'
        echo 'Ejecutando pruebas unitarias'
        sh 'python3 -m unittest discover -v'
      }
    }
    stage('SonarQube Analysis') {
      steps {
        echo 'ETAPA 3: ANALISIS ESTATICO'
        script {
          def scannerHome = tool 'sonarqube-dso'
          withSonarQubeEnv('sonarqube-dso') {
            sh """
              "${scannerHome}/bin/sonar-scanner"
            """
          }
        }
      }
    }
    stage('Deploy') {
      steps {
        echo 'ETAPA 4: DEPLOY'
        echo 'Desplegando aplicacion de prueba'
        sh '''
          mkdir -p despliegue
          cp hello.py despliegue/hello.py
          python3 despliegue/hello.py
        '''
      }
    }
  }
  post {
    success {
      echo 'PIPELINE COMPLETADO CORRECTAMENTE'
    }
    failure {
      echo 'ERROR EN LA EJECUCION DEL PIPELINE'
    }
  }
}