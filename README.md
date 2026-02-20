# TerminalIoT Predictor

## Overview
A predictive maintenance model engineered to analyze high-frequency time-series sensor data via **MQTT**. It leverages **Python** and **Scikit-learn** to forecast automated equipment failures, effectively reducing unexpected downtime.

## Features
- **Real-Time Analysis**: Processes high-frequency telemetry data from industrial IoT sensors.
- **Predictive Modeling**: random Forest classifier (Scikit-learn) with 93% accuracy in failure forecasting.
- **MQTT Integration**: Seamless ingestion of sensor streams.
- **Containerized Deployment**: Dockerized pipeline for easy integration into automated terminal environments.

## Tech Stack
- **Language**: Python
- **ML Library**: Scikit-learn, Pandas, NumPy
- **Protocol**: MQTT
- **Infrastructure**: Docker

## Usage
### Run Predictor
```bash
python src/predictor.py
```
