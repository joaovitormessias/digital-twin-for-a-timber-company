Como transformar sinais de uma máquina em informações úteis para acompanhar uma operação?

Desenvolvi um protótipo de telemetria industrial com Python, MQTT, ThingsBoard, FastAPI e PostgreSQL, usando dados sintéticos de uma serra. O Grafana permite acompanhar temperatura, vibração e corrente do motor.

O simulador publica via MQTT. O backend consulta periodicamente o ThingsBoard, mantém um histórico recente, persiste snapshots no PostgreSQL e expõe endpoints de estado e alertas.

Em um cenário controlado, alterei a temperatura-alvo para 85 °C. Acima de 80 °C, o painel indicou atenção e a API retornou WARNING com o motivo TEMPERATURE.

Depois de restaurar o alvo normal e reiniciar o simulador, confirmei OK, sem alertas ativos. A queda brusca de temperatura ocorreu pela reinicialização do estado; não representa resfriamento físico nem correção automática.

A classificação usa regras determinísticas no backend. Assim, é possível conferir a leitura e o limite que dispararam o alerta.

O dashboard também ajudou a identificar uma lógica que acumulava temperatura indefinidamente. Corrigi o simulador para oscilar em torno de valores-alvo, em um modelo ilustrativo.

Próximos passos: detectar leituras antigas, tratar dados incompletos e evitar snapshots duplicados.

É um projeto de estudo com dados simulados, sem validação em equipamento físico.

Código e documentação:
https://github.com/joaovitormessias/digital-twin-for-a-timber-company

#Python #Backend #MQTT #IoT #Grafana
