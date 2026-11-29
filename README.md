# Site WELCAM Ferramentaria e Automação (Streamlit)

Site público de apresentação: topo, duas frentes (Ferramentaria e Automação), tipos de jiga, casos,
missão/visão/objetivos, clientes e formulário de contato (envia e-mail para automacao@fourengenharia.com.br).

## 1. Testar no computador
```bash
pip install -r requirements.txt
streamlit run app.py
```

## 2. Subir para o GitHub
1. Crie uma conta em github.com e um repositório **público** (ex.: `welcam-site`).
2. Envie TODOS os arquivos desta pasta (incluindo `assets/` e `.streamlit/config.toml`).
   Pelo navegador: *Add file → Upload files* (arraste a pasta inteira). Ou pelo terminal:
   ```bash
   git init && git add . && git commit -m "Site WELCAM"
   git branch -M main
   git remote add origin https://github.com/SEU_USUARIO/welcam-site.git
   git push -u origin main
   ```
   Não suba `.streamlit/secrets.toml` (já está no `.gitignore`).

## 3. Publicar no Streamlit Community Cloud
1. Entre em https://share.streamlit.io com a conta do GitHub.
2. **Create app** → escolha o repositório, branch `main`, arquivo `app.py` → **Deploy**.
3. Para o formulário enviar e-mail: no app, **Settings → Secrets**, cole o conteúdo de
   `.streamlit/secrets.toml.example` com os dados reais (veja abaixo) e salve.
4. O link público fica no formato `https://nome-escolhido.streamlit.app`.

## E-mail do formulário (Gmail)
- Use uma conta Gmail para ENVIAR as mensagens (ex.: uma conta só da empresa).
- Ative a verificação em duas etapas e crie uma **senha de app** (16 caracteres) em
  Conta Google → Segurança → Senhas de app.
- O destino das mensagens é `destino` nos Secrets (hoje: automacao@fourengenharia.com.br).
- Sem os Secrets, o site funciona normalmente e o formulário pede para escrever direto ao e-mail.

## Editar textos
Todos os textos (slogan, missão, visão, objetivos, e-mail, CNPJ…) ficam no começo do `app.py`,
na seção "TEXTOS E DADOS DA EMPRESA". Faça o commit no GitHub e o site atualiza sozinho.

## Observações
- Apps gratuitos "dormem" após dias sem visitas; a primeira visita depois disso demora alguns segundos.
- O plano gratuito não aceita domínio próprio (www.welcam.com.br); só o link `.streamlit.app`.
