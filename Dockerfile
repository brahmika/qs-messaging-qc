# FROM ubuntu:22.04

# # Prevent interactive prompts during installation
# ENV DEBIAN_FRONTEND=noninteractive

# # Install system dependencies
# RUN apt-get update && apt-get install -y \
#     build-essential \
#     cmake \
#     git \
#     libssl-dev \
#     python3 \
#     python3-pip \
#     python3-dev \
#     ninja-build \
#     && rm -rf /var/lib/apt/lists/*

# # Build and install liboqs (Open Quantum Safe)
# RUN git clone --depth 1 https://github.com/open-quantum-safe/liboqs.git && \
#     cd liboqs && \
#     mkdir build && cd build && \
#     cmake -GNinja -DCMAKE_INSTALL_PREFIX=/usr/local -DOQS_BUILD_ONLY_LIB=ON .. && \
#     ninja && ninja install && \
#     ldconfig && \
#     cd ../.. && rm -rf liboqs

# # Install Python dependencies
# RUN pip3 install --no-cache-dir \
#     liboqs-python==0.8.0 \
#     Flask==2.3.3 \
#     Flask-SocketIO==5.3.6 \
#     cryptography==41.0.4

# # Set working directory
# WORKDIR /app

# # Copy application files
# COPY . .

# # Expose port 5000
# EXPOSE 5000

# # Run the application
# CMD ["python3", "app.py"]

# FROM python:3.9-slim

# # Install system dependencies
# RUN apt-get update && apt-get install -y \
#     build-essential \
#     cmake \
#     git \
#     libssl-dev \
#     pkg-config \
#     && rm -rf /var/lib/apt/lists/*

# # Set working directory
# WORKDIR /app

# # Copy requirements first for better caching
# COPY requirements.txt .

# # Install Python packages
# RUN pip install --no-cache-dir --upgrade pip && \
#     pip install --no-cache-dir -r requirements.txt

# # Try to install OQS (might fail, we'll handle it)
# RUN pip install --no-cache-dir liboqs-python || echo "OQS installation failed, will use fallback"

# # Copy application
# COPY . .

# # Expose port
# EXPOSE 5000

# # Run the app
# CMD ["python", "app.py"]

FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    ninja-build \
    git \
    libssl-dev \
    python3-dev \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Build and install liboqs
RUN git clone https://github.com/open-quantum-safe/liboqs.git /tmp/liboqs \
    && mkdir /tmp/liboqs/build \
    && cd /tmp/liboqs/build \
    && cmake -GNinja -DCMAKE_INSTALL_PREFIX=/usr/local -DOQS_USE_OPENSSL=ON .. \
    && ninja \
    && ninja install \
    && rm -rf /tmp/liboqs

# Install liboqs-python from source (PEP 517 build)
RUN git clone https://github.com/open-quantum-safe/liboqs-python.git /tmp/liboqs-python \
    && pip install /tmp/liboqs-python \
    && rm -rf /tmp/liboqs-python


# Install remaining requirements (without liboqs-python)
COPY requirements.txt .
RUN grep -v "liboqs-python" requirements.txt > requirements-clean.txt \
    && pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements-clean.txt

# Copy app
COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
