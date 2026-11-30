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

## E-mail do formulário (KingHost)
- O envio usa o servidor SMTP da KingHost: `smtpi.kinghost.net`, porta `465` (SSL).
- `usuario` = e-mail completo da conta (o mesmo do webmail) e `senha` = a senha dessa conta.
- `destino` = quem recebe as mensagens (hoje: automacao@fourengenharia.com.br).
- Cole tudo em **Settings → Secrets** do app no Streamlit Cloud (nunca no GitHub).
- Alternativa com Gmail: veja o exemplo comentado em `.streamlit/secrets.toml.example`.
- Sem os Secrets, o site funciona normalmente e o formulário pede para escrever direto ao e-mail.

## Editar textos
Todos os textos (slogan, missão, visão, objetivos, e-mail, CNPJ…) ficam no começo do `app.py`,
na seção "TEXTOS E DADOS DA EMPRESA". Faça o commit no GitHub e o site atualiza sozinho.

## Observações
- Apps gratuitos "dormem" após dias sem visitas; a primeira visita depois disso demora alguns segundos.
- O plano gratuito não aceita domínio próprio (www.welcam.com.br); só o link `.streamlit.app`.

## Logos de clientes

Os logos ficam em `assets/clientes/`, um arquivo por cliente (png, jpg, jpeg, webp ou svg).
Para incluir um cliente novo, coloque o arquivo nessa pasta, faça `git add .`, `git commit` e `git push`.
O site lê a pasta sozinho, sem mexer no `app.py`.

- Ordem: alfabética pelo nome do arquivo. Para escolher a ordem, comece o nome com número (`01-abb.png`, `02-weg.png`).
- Use o logo recortado rente, com fundo branco ou transparente.
- Para tirar um cliente, apague o arquivo.
