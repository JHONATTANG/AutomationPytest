FROM n8nio/n8n

# 1. Cambiar temporalmente a root para instalar dependencias
USER root

# 2. Instalar paquetes del sistema
RUN apk add --no-cache --virtual .build-deps \
    python3 \
    make \
    g++ \
    git

# 3. Instalar módulos globales de Node
RUN npm install -g axios xpath-html

# 4. Limpiar y volver al usuario original
RUN apk del .build-deps
USER node