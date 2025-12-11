# --- Etapa 1: Imagen Base ---
# Usamos nginx:alpine. 'nginx' es el software del servidor web.
# 'alpine' es una distribución de Linux ultra-ligera (~5MB).
# Esto reduce el tamaño de nuestra imagen final y la superficie de ataque.
FROM nginx:alpine

# --- Metadatos (Opcional pero buena práctica) ---
# Define quién mantiene esta imagen.
LABEL maintainer="tu.nombre@universidad.edu"
LABEL description="Servidor web NGINX para la PWA de la Práctica 7."

# --- Etapa 2: Copia de Artefactos ---
# Copiamos todo el contenido de la carpeta actual (indicada por '.')
# al directorio por defecto donde NGINX sirve archivos estáticos
# dentro del contenedor: /usr/share/nginx/html
# Esto incluye index.html, sw.js, manifest.json, css, app.js, e images/
COPY . /usr/share/nginx/html

# --- Etapa 3: Configuración de Red ---
# Informamos a Docker que el contenedor escuchará en el puerto 80
# en tiempo de ejecución. NGINX escucha en el 80 por defecto.
EXPOSE 80

# --- Etapa 4: Comando de Ejecución ---
# Este es el comando que se ejecutará cuando el contenedor arranque.
# "nginx" inicia el servidor.
# "-g daemon off;" es crucial: le dice a NGINX que corra en 
# primer plano (foreground). Los contenedores Docker requieren
# un proceso en primer plano; si se ejecuta como 'daemon' (background),
# Docker pensará que la app ha terminado y detendrá el contenedor.
CMD ["nginx", "-g", "daemon off;"]


