# 💼 Orquestrador de Inteligência de Mercado & Leads B2B

Este é um sistema de **Agentes de IA Cooperativos** projetado para democratizar o acesso à inteligência comercial para Pequenas e Médias Empresas (PMEs) que vendem no modelo B2B. 

O projeto automatiza a etapa de prospecção e qualificação de leads, realizando varreduras em tempo real na web para estruturar relatórios comerciais estratégicos e roteiros de abordagem personalizados.

---

## 🛡️ Diferenciais Técnicos e Governança (Enterprise Ready)

* **Multi-Agentes Especialistas:** Separação de responsabilidades entre um *Agente Pesquisador* (focado em extração e limpeza de dados da web) e um *Agente Analista* (focado em inteligência de negócios).
* **Guardrails de Entrada (Input Protection):** Validação ativa via Regex para bloquear o envio acidental de dados pessoais sensíveis (PII), como CPFs ou e-mails, e mitigar ataques de Prompt Injection.
* **Guardrails de Saída (Output Security):** Verificação de segurança na resposta da LLM para impedir o vazamento acidental de chaves de API ou credenciais de infraestrutura.
* **Modo de Contingência (Resiliência):** Caso a busca em tempo real sofra instabilidade ou o lead seja extremamente de nicho, o sistema ativa um protocolo de fallback usando o conhecimento interno da LLM para garantir que o usuário nunca fique sem resposta.

---

## 🏗️ Como Executar o Projeto

1. Instale as dependências necessárias:
   ```bash
   pip install -r requirements.txt


2. Configure sua chave da Groq no terminal:

    set GROQ_API_KEY=sua_chave_aqui

3. Inicialize a aplicação Streamlit:

    python -m streamlit run app.py

4. Tecnologias Utilizadas:

Python 3.12+
LangChain & ChatGroq (Llama 3.3)
Pydantic (Output Estruturado)
DuckDuckGo Search (DDGS) (Extração de dados web)
Streamlit (Interface do Usuário)    