# 🏨 Hotel Info Agent

Agente virtual de atendimento para hotel criado no **Azure AI Foundry**. Ele responde dúvidas de hóspedes 24/7 (check-in, política de pets, Wi-Fi, restaurante) usando apenas os documentos oficiais do hotel.

## 📁 Estrutura do Projeto
* `/src` — Código Python do agente
* `/docs` — Arquitetura e documentação da API
* `/tests` — Cenários de teste e validação das respostas do agente

## ⚙️ Como Configurar e Instalar
1. Instale as dependências:
   `pip install azure-ai-projects azure-identity`
2. Configure o endpoint do projeto e o ID do agente no código.
3. Execute no terminal:
   `python src/agent.py`

## 📖 História de Usuário
Sara, uma hóspede do hotel, usa o chat à noite para confirmar se pode levar seu cachorro de pequeno porte e o horário do café da manhã — resolvendo tudo em segundos sem precisar ligar na recepção.

## 🧠 Reflexão e Lições Aprendidas
* **O que funcionou bem:** O agente respondeu com precisão consultando apenas a base oficial do hotel.
* **Desafio e solução:** Ajustei as instruções do sistema para evitar respostas fora do escopo (como alterações financeiras) e protegi as credenciais de API usando autenticação segura.

## 📄 Licença
MIT
