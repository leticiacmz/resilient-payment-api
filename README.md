# 💳 Resilient Payment API

🇧🇷 [Português](#português) | 🇺🇸 [English](#english)

---

## 🇧🇷 Português {#português}

API de simulação de pagamentos com foco em **confiabilidade, integração de sistemas e observabilidade**, inspirada em cenários reais de backend.

---

### 🚀 Principais pontos

- Retry com backoff exponencial
- Integração com serviço externo simulado
- Logs estruturados
- Métricas com Prometheus
- Arquitetura em camadas

---

### 🏗️ Arquitetura

Client → API (FastAPI)
↓
Routes
↓
Services
↓
Integração externa (simulada)
↓
Retry + Backoff
↓
Observabilidade (logs + metrics)

---

### 🔎 Endpoints

| Endpoint   | Descrição                     |
|------------|-------------------------------|
| `/process` | Processa pagamento (simulado) |
| `/health`  | Status da aplicação           |
| `/metrics` | Métricas Prometheus           |

---

### ▶️ Rodar

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
⚙️ Configuração

Crie um arquivo .env na raiz do projeto:

RETRY_ATTEMPTS=3
🚧 Próximos passos
Implementar circuit breaker
Adicionar fila com RabbitMQ
Criar dashboard com Grafana
Deploy em AWS
Adicionar autenticação e autorização
Melhorar testes automatizados
## 🇺🇸 English {#english}

A payment simulation API focused on reliability, system integration, and observability, inspired by real-world backend scenarios.

🚀 Key Features
Retry with exponential backoff
External service integration (simulated)
Structured logging
Metrics with Prometheus
Layered architecture
🏗️ Architecture
Client → API (FastAPI)
           ↓
       Routes
           ↓
       Services
           ↓
 External integration (simulated)
           ↓
 Retry + Backoff
           ↓
 Observability (logs + metrics)
🔎 Endpoints
Endpoint Description
/process Process payment (simulated)
/health Application status
/metrics Prometheus metrics
▶️ Run
pip install -r requirements.txt
uvicorn app.main:app --reload
⚙️ Configuration

Create a .env file in the project root:

RETRY_ATTEMPTS=3
🚧 Next Steps
Implement circuit breaker
Add message queue with RabbitMQ
Create monitoring dashboard with Grafana
Deploy to AWS
Add authentication and authorization
Improve automated test coverage
👩‍💻 Author

Developed by Letícia Cruz
