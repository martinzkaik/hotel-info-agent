import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

PROJECT_ENDPOINT = "https://kaikmartins-9837-resource.services.ai.azure.com/api/projects/kaikmartins-9837"
AGENT_ID = os.getenv("AGENT_ID", "seu_agent_id_aqui")

def perguntar_ao_agente(pergunta: str) -> str:
    client = AIProjectClient(
        credential=DefaultAzureCredential(),
        endpoint=PROJECT_ENDPOINT
    )

    with client:
        # 1. Percepção: cria sessão e envia a pergunta
        thread = client.agents.threads.create()
        client.agents.messages.create(
            thread_id=thread.id,
            role="user",
            content=pergunta
        )

        # 2. Raciocínio: processa usando a base do hotel
        run = client.agents.runs.create_and_process(
            thread_id=thread.id,
            agent_id=AGENT_ID
        )

        if run.status == "failed":
            return f"Erro no processamento: {run.last_error}"

        # 3. Ação: retorna a resposta final
        messages = client.agents.messages.list(thread_id=thread.id)
        for msg in messages:
            if msg.role == "assistant":
                return msg.content[0].text.value

if __name__ == "__main__":
    print(perguntar_ao_agente("Qual o horário de check-in e vocês aceitam pets?"))
