# 1. Usar una imagen base oficial de Python
FROM python:3.9-slim

# 2. Establecer el directorio de trabajo dentro del contenedor
WORKDIR /app

# 3. Copiar los archivos de dependencias al contenedor
COPY requirements.txt .

# 4. Instalar las dependencias
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copiar el resto del código de la aplicación
COPY . .

# 6. Exponer el puerto en el que correrá la aplicación
EXPOSE 5000

# 7. Comando para ejecutar la aplicación cuando se inicie el contenedor
CMD ["python", "app.py"]


