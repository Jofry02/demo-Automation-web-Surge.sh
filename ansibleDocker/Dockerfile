FROM ubuntu:latest

# Instalar SSH, sudo y herramientas básicas
RUN apt-get update && apt-get install -y openssh-server sudo python3 && \
    mkdir -p /var/run/sshd

# Crear usuario 'ansible' con contraseña 'ansible'
RUN useradd -rm -d /home/ansible -s /bin/bash -g root -G sudo ansible && \
    echo 'ansible:ansible' | chpasswd

# Permitir que el usuario ansible use sudo sin ingresar contraseña
RUN echo 'ansible ALL=(ALL) NOPASSWD:ALL' >> /etc/sudoers

# Configuración básica de SSH
RUN sed -i 's/#PermitRootLogin prohibit-password/PermitRootLogin yes/' /etc/ssh/sshd_config

EXPOSE 22

# Iniciar el servicio SSH al encender el contenedor
CMD ["/usr/sbin/sshd", "-D"]