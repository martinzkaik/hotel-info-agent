# Testes e Validação — Hotel Info Agent

Aqui estão os principais testes que rodei no Playground do Azure AI Foundry para garantir que o agente responde com precisão e não inventa informações fora dos documentos do hotel.

## Cenários validados

* **Horários de check-in e check-out:** perguntei os horários padrão de entrada e saída. O agente trouxe os dados certinhos do manual e citou o documento de origem.
* **Política de pets:** testei dúvidas sobre animais de estimação. Ele explicou as regras e taxas exatamente como está no regulamento, sem acrescentar nada por conta própria.
* **Acesso ao Wi-Fi:** validei perguntas sobre rede e senha para hóspedes. A resposta veio direta com as instruções do guia oficial.
* **Restaurante e Spa:** consultei horários de funcionamento e serviços disponíveis. O agente listou tudo conforme os documentos carregados.
* **Perguntas fora de contexto:** fiz perguntas sobre previsão do tempo e cotação do dólar para testar o limite do agente. Ele recusou educadamente e explicou que só atende assuntos relacionados ao hotel.

## Observações do monitoramento

Durante as baterias de teste no Azure AI Foundry, o agente manteve 100% das respostas ancoradas nos 5 arquivos da base (Oakwood Hotel), sempre mostrando as citações das fontes. O consumo total registrado nos logs de avaliação ficou em torno de 32K tokens, com tempo de resposta rápido para atendimento contínuo.
