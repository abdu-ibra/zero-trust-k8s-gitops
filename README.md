# 🔐 Zero-Trust GitOps Kubernetes Platform

[![Kubernetes](https://img.shields.io/badge/kubernetes-%23326ce5.svg?style=for-the-badge&logo=kubernetes&logoColor=white)](https://kubernetes.io/)
[![ArgoCD](https://img.shields.io/badge/ArgoCD-%23EF7B4D.svg?style=for-the-badge&logo=argo&logoColor=white)](https://argo-cd.readthedocs.io/)
[![GitHub Actions](https://img.shields.io/badge/github%20actions-%232671E5.svg?style=for-the-badge&logo=githubactions&logoColor=white)](https://github.com/features/actions)
[![Security](https://img.shields.io/badge/Security-Zero%20Trust-success?style=for-the-badge)](#)

## 📖 Overview
This repository contains the declarative infrastructure and policies for a **Zero-Trust GitOps Proof-of-Concept**. 

The core objective of this project is to secure the software supply chain by moving beyond passive image scanning to **strict cryptographic admission control**. By leveraging modern CNCF tooling, this cluster is locked down to entirely reject rogue or unsigned workloads at the API level, ensuring that only artifacts produced by an authorized CI/CD pipeline are permitted to run.

## 🏗️ Architecture & Workflow

The platform operates on a continuous, self-healing loop that enforces security through identity and policy:

1. **Build & Sign (GitHub Actions + Cosign):** Container images are built and cryptographically signed using keyless OIDC identity (`token.actions.githubusercontent.com`). No static, long-lived keys are used.
2. **GitOps State (ArgoCD):** ArgoCD continuously monitors this repository and reconciles the cluster state. Any manual modifications to the security policies via `kubectl` are instantly overwritten, eliminating configuration drift.
3. **Strict Enforcement (Kyverno CEL):** The cluster utilizes Kyverno v1.20+ with the modern Common Expression Language (CEL) engine. A wildcard `ImageValidatingPolicy` intercepts all image pulls and verifies the Cosign signature.
4. **Hard-Block:** If an unsigned image (e.g., a standard `nginx` container from Docker Hub) attempts to deploy, the Kyverno admission webhook hard-blocks the request.

## 🚀 Tech Stack
* **Local Cluster:** Kubernetes (`kind`)
* **GitOps Engine:** ArgoCD
* **Policy Engine:** Kyverno (v1.20+ CEL Engine)
* **Signature & Identity:** Sigstore Cosign (Keyless OIDC)
* **CI/CD:** GitHub Actions

## 🛡️ Proof of Concept: The Zero-Trust Gate
When an unauthorized, unsigned image attempts to enter the cluster, it is actively rejected by the API server. 

**Command:**
```bash
kubectl run test-unsigned --image=nginx
```

**Result:**
```text
Error from server: admission webhook "ivpol.validate.kyverno.svc-fail" denied the request: 
Policy verify-image-signature failed: Zero-Trust Gate: Image must be signed by the authorized GitHub Actions pipeline.; 
verification details: image "docker.io/nginx:latest...", attestor "cosign": failed to verify cosign signatures: no signatures found
```

## 📂 Repository Structure
* `/gitops/policies/` - Contains the Kyverno `ImageValidatingPolicy` enforcing the `validationActions: ["Deny"]` and `failurePolicy: Fail` rules.
* `/.github/workflows/` - (If applicable) CI/CD pipelines defining the build and OIDC signing steps.

## 💡 Key Features
* **Fail-Closed Security:** Policies are set to explicitly deny and fail on error, preventing workloads from silently bypassing the gate during a lookup failure.
* **Wildcard Interception:** The policy targets `glob: "*"` ensuring *every* incoming container is evaluated, closing typical namespace or registry loop-holes.
* **Self-Healing:** ArgoCD actively prevents tampering with the Kyverno security policies. 