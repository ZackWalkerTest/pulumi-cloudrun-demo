# Pulumi Cloud Run Demo

## Overview

This project uses Pulumi to deploy a simple containerized Node.js application to Google Cloud Run.

The application displays a configurable message using an environment variable managed through Pulumi config.

The infrastructure is intentionally organized as a reusable ComponentResource to demonstrate Pulumi's infrastructure-as-software abstraction model.

---

# Architecture

```text
Source Code
   ↓
Docker Build
   ↓
Docker Image
   ↓
Artifact Registry
   ↓
Cloud Run Deployment
   ↓
Public HTTPS Endpoint
```

---

# Project Structure

```text
pulumi-cloudrun-demo/
├── app/
│   ├── Dockerfile
│   ├── package.json
│   └── server.js
│
└── infra/
    ├── __main__.py
    ├── webapp.py
    ├── Pulumi.yaml
    └── requirements.txt
```

---

# Application

The Node.js application reads a `MESSAGE` environment variable and displays it in the browser.

Example:

```javascript
const message = process.env.MESSAGE || 'default-message';
```

---

# Infrastructure

The infrastructure is implemented using a Pulumi `ComponentResource` called `WebApplication`.

The component creates:

* Artifact Registry repository
* Docker image build and push
* Cloud Run service
* Public IAM access
* Application URL output

---

# Prerequisites

* Python 3.11+
* Docker Desktop
* Pulumi CLI
* Google Cloud SDK (`gcloud`)
* Google Cloud project

---

# Setup

## Authenticate with Google Cloud

```bash
gcloud auth login
gcloud auth application-default login
gcloud auth configure-docker us-central1-docker.pkg.dev
```

---

## Configure Pulumi

```bash
pulumi config set gcp:project YOUR_PROJECT_ID
pulumi config set gcp:region us-central1
pulumi config set message "hello-world"
```

---

# Required APIs

Enable these Google Cloud APIs:

* Artifact Registry API
* Cloud Run Admin API
* Compute Engine API

---

# Deploy

From the `infra/` directory:

```bash
pulumi up
```

Pulumi will:

1. Build the Docker image
2. Push the image to Artifact Registry
3. Deploy the application to Cloud Run
4. Output the public URL

---

# Update the Message

```bash
pulumi config set message "updated-message"
pulumi up
```

Refresh the application URL to see the updated value.

---

# Local Testing

Build locally:

```bash
cd app
docker build -t pulumi-demo .
```

Run locally:

```bash
docker run -p 8080:8080 -e MESSAGE="hello-local" pulumi-demo
```

Open:

```text
http://localhost:8080
```

---

# Design Decisions

## Why Cloud Run?

Cloud Run provides a simple managed container platform without requiring Kubernetes or VM management.

## Why a ComponentResource?

The `ComponentResource` groups related infrastructure into a reusable abstraction instead of defining everything directly in `__main__.py`.

---

# Technologies Used

* Pulumi
* Python
* Google Cloud Run
* Artifact Registry
* Docker
* Node.js
* Express
