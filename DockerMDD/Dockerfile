#
# NOTE: THIS DOCKERFILE IS GENERATED VIA "apply-templates.sh"
#
# PLEASE DO NOT EDIT IT DIRECTLY.
#

FROM python:3.11

# Instalar el paquete de locales
RUN apt-get update && apt-get install -y locales

# Genera el locale C.utf8
RUN locale-gen C.UTF-8

# Establece las variables de entorno
ENV LANG=C.UTF-8
ENV LANGUAGE=C.UTF-8
ENV LC_ALL=C.UTF-8

# Instala tzdata y configura la zona horaria para Santiago de Chile
ENV TZ=America/Santiago
RUN apt-get update && apt-get install -y tzdata && \
    ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo $TZ > /etc/timezone && \
    dpkg-reconfigure -f noninteractive tzdata && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

    
# Copiar tu código de aplicación
COPY . /home/procesos
WORKDIR /home/procesos

# Instala distutils para que funcione setuptools
RUN apt-get update && \
    apt-get install -y python3-distutils && \
    rm -rf /var/lib/apt/lists/*

# Instalar cualquier paquete de Python requerido
RUN pip install -r requirements.txt

# Comando para ejecutar tu aplicación
CMD ["python", "MidRequest1.0.py"]






#FROM python:latest

#WORKDIR /app

#COPY requirements.txt ./
#RUN apt-get update && apt-get install -y python3-distutils
#RUN pip install --no-cache-dir -r requirements.txt

# Instala locales y configura es_LA.UTF-8
#RUN apt-get update && \
#    apt-get install -y locales && \
#    sed -i '/es_LA.UTF-8/s/^# //g' /etc/locale.gen && \
#    locale-gen

# Establece la variable de entorno para usar es_LA.UTF-8 como la configuración regional predeterminada
#ENV LANG=es_LA.UTF-8
#ENV LANGUAGE=es_LA:es
#ENV LC_ALL=es_LA.UTF-8

#COPY . .

#CMD ["python","generaReporteCamaraCompV1.3.py"]