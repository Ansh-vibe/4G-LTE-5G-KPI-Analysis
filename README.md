# 📶 4G LTE & 5G NR Network KPI Analysis

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-orange.svg)](https://pandas.pydata.org/)
[![Status](https://img.shields.io/badge/Status-Completed-success.svg)]()

A telecom engineering analytics project evaluating key performance indicators (KPIs) across cell-site infrastructures to isolate performance bottlenecks, latency degradation, and service availability gaps between 4G LTE and modern 5G NR networks.

---

## 📋 Executive Summary
This project models and analyzes cellular performance metrics to understand site-level behavior. By tracking key variables like **latency, packet loss, throughput, availability, and call drop rates**, the analysis highlights degraded cells requiring RF, core, or transmission optimization.

---

## 📊 Key Metrics & Dataset Structure
The project processes automated and simulated site logs tracking the following parameters:
* **Latency (ms):** Measures radio and network transmission delays.
* **Throughput (Mbps):** Evaluates user data rate efficiency.
* **Packet Loss (%):** Tracks network reliability and data packet corruption/drops.
* **Availability (%):** Monitors cell uptime and operational stability.
* **Call Drop Rate (%):** Identifies service drops and radio link failures.

---

## 📂 Repository Structure
```text
├── lte_5g_kpi_data.csv        # Simulated cell-site KPI metrics dataset
├── lte_5g_kpi_data.py         # Data generation and parsing script
└── 4G_LTE_5G_KPI_Analysis.pdf # Comprehensive technical report document
