# 🏗️ Arquitetura e API

## Fluxo do Código (Percepção → Raciocínio → Ação)
1. **Percepção:** O código recebe a pergunta do usuário (`content`) e cria uma mensagem na sessão (`thread`).
2. **Raciocínio:** O Azure AI Foundry busca a resposta nos documentos do hotel (`create_and_process`).
3. **Ação:** O código recupera a resposta pronta (`messages.list`) e exibe ao usuário.

## Endpoint da API
* **Project Endpoint:** `https://kaikmartins-9837-resource.services.ai.azure.com/api/projects/kaikmartins-9837`

### Exemplo de Requisição (JSON)
```json
{ "role": "user", "content": "Qual o horário do check-in?" }
