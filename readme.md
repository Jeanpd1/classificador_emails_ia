# AutoU - Classificador Inteligente de E-mails

Este projeto é uma solução Fullstack desenvolvida como parte do desafio técnico para a vaga na **AutoU**. 

A aplicação automatiza a triagem de emails utilizando **Inteligência Artificial** para ler, interpretar e classificar e-mails em "Produtivo" ou "Improdutivo", além de gerar sugestões de resposta automáticas.

---

## Funcionalidades

- **Upload Versátil:** Aceita arquivos `.pdf` ou texto colado diretamente.
- **IA de Última Geração:** Integração com **Google Gemini** (via API gratuita) para análise de contexto.
- **Classificação Automática:**
  - **Produtivo:** Solicitações de suporte, dúvidas, status de projetos.
  - **Improdutivo:** Spam, agradecimentos simples, felicitações.
- **Resposta Sugerida:** Gera um rascunho de resposta adequado à categoria.
- **Dockerizado:** Ambiente totalmente isolado e reprodutível via Docker Compose.

---

## Tecnologias Utilizadas

- **Backend:** Python 3.12, Flask.
- **Frontend:** HTML5, CSS3, JavaScript.
- **Inteligência Artificial:** Google Gemini.
- **Infraestrutura:** Docker & Docker Compose.
- **Deploy:** Render.

---

## Como Rodar com Docker (Recomendado)

O projeto está configurado com **Docker Compose** para garantir que funcione em qualquer máquina sem conflitos de dependência.

### 1. Clone o repositório
```bash
git clone https://github.com/Jeanpd1/classificador_emails_ia.git
cd classificador_emails_ia
```

### 2. Configure a chave de API (Obrigatório)
Por segurança, as chaves de API não ficam online no repositório. Você precisa configurar a sua localmente para que o Docker possa injetá-la no container.

1. Renomeie o arquivo de exemplo **env.example** para **.env**   
2. Abra o arquivo `.env` em um editor de texto.
3. Cole sua chave da API do Google Gemini onde diz `insira_sua_chave_aqui`.
   - **Nota:** Se você não tem uma chave, obtenha gratuitamente no [Google AI Studio](https://aistudio.google.com/app/apikey).

### 3. Execute o Projeto
Com o Docker instalado, execute o comando abaixo. Ele irá construir a imagem e subir o servidor automaticamente:

```bash
docker compose up --build
```

### 4. Acesse a Aplicação
Abra seu navegador e vá para:
**http://localhost:5000**

---

## Como Rodar Manualmente (Linux) 

Caso prefira rodar diretamente no Python local:

1. Crie um ambiente virtual:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  
   # ou venv\Scripts\activate no Windows
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure o `.env` (igual ao passo 2 do Docker acima).

4. Inicie o servidor:
   ```bash
   python3 app.py
   ```

---

## Decisões Técnicas

### Por que Docker?
Utilizei Docker para garantir a consistência do ambiente. 
- **Dockerfile:** Utiliza uma imagem `python:3.12-slim` para manter o container leve.
- **Docker Compose:** Orquestra a execução, mapeando a porta 5000 e injetando as variáveis de ambiente de forma segura, sem expor chaves no script.

### Por que Google Gemini?
Optei pela API do Google Gemini (modelo `gemini-flash-latest`) por ser extremamente rápida, possuir uma camada gratuita generosa para testes e oferecer excelente capacidade de compreensão de contexto em português.

### Estrutura do Projeto
- `app.py`: Servidor Flask e lógica de conexão com a IA.
- `Dockerfile` & `docker-compose.yml`: Configurações de containerização.
- `templates/`: Interface Web (Frontend).
- `.env.example`: Modelo para configuração das variáveis.

---

### Melhorias Futuras
Para as próximas versões do sistema, planeja-se a implementação de um Score de Probabilidade.

O objetivo é que a IA retorne, além da classificação ("Produtivo"/"Improdutivo"), uma pontuação percentual de confiança (ex: 85% de certeza). Isso permitirá que o usuário visualize a margem de precisão da análise, facilitando a tomada de decisão em casos ambíguos ou de fronteira.

## Links

- **Aplicação Online (Demo):** [Deploy](https://desafio-autou-jean-pedersoli.onrender.com/)

---

Desenvolvido por **Jean** para o Desafio fullstack da AutoU.