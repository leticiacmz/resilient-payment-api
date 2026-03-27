# 💳 Resilient Payment API

🇧🇷 [Português](#-português) | 🇺🇸 [English](#-english)

## 🇧🇷 Português

API de simulação de pagamentos com foco em **confiabilidade, integração de sistemas e observabilidade**, inspirada em cenários reais.

### 🚀 Principais pontos

- Retry com backoff exponencial
- Integração com serviço externo simulado
- Logs estruturados
- Métricas com Prometheus
- Arquitetura em camadas

### ▶️ Rodar

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload


---

## 🇺🇸 English

A payment simulation API focused on **reliability, system integration, and observability**, inspired by real-world backend scenarios.

### 🚀 Key Features

- Retry with exponential backoff
- External service integration (simulated)
- Structured logging
- Metrics with Prometheus
- Layered architecture

### ▶️ Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload