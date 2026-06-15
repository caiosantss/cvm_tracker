# CVM Tracker
 
Monitor que verifica documentos novos publicados na CVM por empresas escolhidas (CNPJ) e envia notificação no Telegram com o link do documento.
 
## Fontes monitoradas
 
- **IPE** — Fatos Relevantes, Comunicados, Assembleias
- **ITR** — Balanço trimestral
- **DFP** — Balanço anual
  
Os dados vêm dos ZIPs do Portal de Dados Abertos da CVM (`dados.cvm.gov.br`). O estado (documentos já notificados) fica em SQLite, persistido entre execuções via GitHub Actions.
