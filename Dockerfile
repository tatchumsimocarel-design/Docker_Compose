FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && \
    apt-get install -y --no-install-recommends bash iputils-ping && \
    rm -rf /var/lib/apt/lists/*

COPY scripts/ ./scripts/
COPY config/ ./config/

RUN mkdir -p logs reports

RUN chmod +x scripts/*.sh

CMD ["bash", "scripts/run_monitoring.sh"]
