ARG BASE_IMAGE=mcr.microsoft.com/devcontainers/javascript-node:1-20-bookworm

FROM ${BASE_IMAGE}

USER root

ENV DEBIAN_FRONTEND=noninteractive

# =====================================
# SYSTEM
# =====================================

RUN echo "[docker-build] installing system packages" && \
    apt-get update && \
    apt-get install -y --no-install-recommends \
        -o Dpkg::Options::=--force-confdef \
        -o Dpkg::Options::=--force-confold \
        chromium \
        ca-certificates \
        curl \
        fonts-liberation \
        stress-ng && \
    rm -rf /var/lib/apt/lists/*

# =====================================
# ENV
# =====================================

ENV NODE_ENV=production

ENV TZ=UTC

ENV PUPPETEER_SKIP_DOWNLOAD=true

ENV PUPPETEER_EXECUTABLE_PATH=/usr/bin/chromium

# =====================================
# APP
# =====================================

WORKDIR /app

COPY . .

RUN chmod +x /app/scripts/docker_test_entrypoint.sh

# =====================================
# BACKEND
# =====================================

WORKDIR /app/backend

RUN echo "[docker-build] installing backend Node dependencies" && \
    npm ci

WORKDIR /app/backend/experiments

RUN echo "[docker-build] installing experiment Node dependencies" && \
    npm ci

# =====================================
# DIRS
# =====================================

WORKDIR /app/backend

RUN mkdir -p \
    experiments/results \
    experiments/artifacts \
    final_results \
    logs

# =====================================
# PORT
# =====================================

EXPOSE 4000

# =====================================
# HEALTHCHECK
# =====================================

HEALTHCHECK --interval=30s \
    --timeout=5s \
    --start-period=20s \
    --retries=3 \
    CMD curl -f http://localhost:4000/health || exit 1

# =====================================
# START
# =====================================

CMD ["/app/scripts/docker_test_entrypoint.sh"]
