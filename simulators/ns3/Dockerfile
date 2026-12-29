FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-pip g++ cmake ninja-build git curl \
    && rm -rf /var/lib/apt/lists/*
RUN pip3 install --no-cache-dir pandas numpy
WORKDIR /sim
COPY run_ns3_telemetry.py /sim/run_ns3_telemetry.py
CMD ["python3", "/sim/run_ns3_telemetry.py"]
