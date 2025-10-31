# reto-k3s

Este repositorio resuelve el reto de desplegar una aplicación Python FastAPI en Kubernetes local usando k3s, sin depender de Docker Hub ni servicios externos. Todo el proceso es reproducible y verificable en máquina local.

## Descripción

- La aplicación expone tres endpoints:
  - `/health`: Verifica el estado de la app.
  - `/validate-age?age=25`: Valida si la edad es mayor o menor de edad.
  - `/validate-email`: Valida el formato de un email (POST).

- El despliegue se realiza en k3s usando manifiestos Kubernetes y una imagen Docker local.
- El acceso a la app se realiza vía NodePort en el puerto 30080.

## Requisitos

- Docker instalado y funcionando.
- k3s instalado y corriendo en tu máquina local.

## Ejecución

1. Construye la imagen Docker local:
   ```bash
   cd reto-k3s/app
   docker build -t fastapi-app:local .
   ```
2. Importa la imagen al runtime de k3s:
   ```bash
   docker save fastapi-app:local | sudo k3s ctr images import -
   ```
3. Despliega los manifiestos en k3s:
   ```bash
   cd ../k8s
   k3s kubectl apply -f namespace.yaml
   k3s kubectl apply -f deployment.yaml
   k3s kubectl apply -f service.yaml
   ```
4. Verifica que el pod esté corriendo:
   ```bash
   k3s kubectl get pods -n reto3
   ```
5. Prueba los endpoints desde tu máquina local:
   - Health:
     ```bash
     curl -i http://localhost:30080/health
     ```
   - Validación de edad:
     ```bash
     curl -i http://localhost:30080/validate-age?age=25
     ```
   - Validación de email:
     ```bash
     curl -i -X POST http://localhost:30080/validate-email -H 'Content-Type: application/json' -d '{"email": "test@example.com"}'
     ```

## Acceso alternativo vía port-forward

Si prefieres acceder al servicio usando port-forward en vez de NodePort:

```bash
k3s kubectl -n reto3 port-forward svc/fastapi-service 8081:80
```
Luego puedes probar los endpoints en `http://localhost:8081`:

- Health:
  ```bash
  curl -i http://localhost:8081/health
  ```
- Validación de edad:
  ```bash
  curl -i http://localhost:8081/validate-age?age=25
  ```
- Validación de email:
  ```bash
  curl -i -X POST http://localhost:8081/validate-email -H 'Content-Type: application/json' -d '{"email": "test@example.com"}'
  ```

Las respuestas serán las mismas que por NodePort.

## Evidencia

Las respuestas esperadas para cada endpoint usando port-forward en el puerto 8081:

- Health:
  ```bash
  curl -i http://localhost:8081/health
  ```
  Respuesta:
  ```
  HTTP/1.1 200 OK
  ...
  {"status":"ok"}
  ```
- Validación de edad:
  ```bash
  curl -i http://localhost:8081/validate-age?age=25
  ```
  Respuesta:
  ```
  HTTP/1.1 200 OK
  ...
  {"valid":true,"message":"Mayor de edad"}
  ```
- Validación de email:
  ```bash
  curl -i -X POST http://localhost:8081/validate-email -H 'Content-Type: application/json' -d '{"email": "test@example.com"}'
  ```
  Respuesta:
  ```
  HTTP/1.1 200 OK
  ...
  {"valid":true,"message":"Email válido"}
  ```

---

Este repositorio se creo con el fin de cumplir con el reto 3 - Litethinking: despliegue local con k3s