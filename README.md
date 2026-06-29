# 🐦 Big Data Twitter Analysis Project

---

## 📌 Overview

This project is a **Big Data distributed system** that analyzes Twitter data using a full pipeline:

- Twitter scraping with Selenium
- Hadoop distributed processing (1 Master + 2 Slaves)
- Flask REST API backend
- Angular dashboard frontend
- HDFS storage system

The goal is to process large-scale Twitter data and visualize hashtag trends.

---

## 🏗️ System Architecture

![Architecture](docs/images/architecture.png)

---

---


### DASHBOARD FORME

![Architecture](docs/images/dashboard.png)

---

## 🖥️ Hadoop Cluster Setup

We use a **distributed Hadoop cluster** deployed on 3 Virtual Machines.

### 🔷 Master Node (NameNode + ResourceManager)
- Manages HDFS metadata
- Coordinates MapReduce jobs
- IP: 192.168.122.100

### 🔷 Slave Node 1 (DataNode + NodeManager)
- Stores distributed data blocks
- Executes Map tasks
- IP: 192.168.122.101

### 🔷 Slave Node 2 (DataNode + NodeManager)
- Stores distributed data blocks
- Executes Reduce tasks
- IP: 192.168.122.102

---

## ⚙️ Data Pipeline

Twitter Scraper → HDFS → Hadoop MapReduce → Flask API → Angular Dashboard

---

## 🌐 Flask API

### Endpoint
GET /result

### Example Response
```json
[
  {
    "key": "#AI",
    "value": 1200
  },
  {
    "key": "#BigData",
    "value": 850
  }
]