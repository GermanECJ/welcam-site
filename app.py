"""Site institucional da WELCAM Ferramentaria e Automação (Streamlit)."""
import base64
import re
import smtplib
import time
import traceback
from email.message import EmailMessage
from pathlib import Path

import streamlit as st

# ============================================================
# TEXTOS E DADOS DA EMPRESA  (edite só esta seção)
# ============================================================
RAZAO_SOCIAL = "WELCAM FERRAMENTARIA E AUTOMAÇÃO LTDA - ME"
CNPJ = "65.900.614/0001-75"
CIDADE = "Campinas, SP"
EMAIL_CONTATO = "automacao@fourengenharia.com.br"  # recebe as mensagens do formulário

SLOGAN_1 = "Soluções inteligentes."
SLOGAN_2 = "Resultados precisos."
HERO_TEXTO = (
    "Projetamos e fabricamos jigas de interface, de teste eletrônico, "
    "de inspeção por câmera e de gravação de firmware para a indústria."
)

FERRAMENTARIA_TEXTO = "Projeto e fabricação com usinagem, tornearia e solda para a sua linha de produção."
FERRAMENTARIA_ITENS = [
    "Projetos mecânicos",
    "Dispositivos de fixação e interface",
    "Manufatura aditiva (impressão 3D)",
]
AUTOMACAO_TEXTO = "Sistemas com tela touch, controle de instrumentos e registro dos resultados de cada ciclo."
AUTOMACAO_ITENS = [
    "Automação industrial",
    "Jigas de teste eletrônico (ICT / FCT)",
    "Jigas de inspeção por câmera",
    "Jigas de gravação de firmware",
]

SOBRE_TITULO = "Do projeto mecânico à automação, em Campinas"
SOBRE_TEXTO = (
    "A WELCAM Ferramentaria e Automação une usinagem, projeto mecânico e eletrônica "
    "para entregar jigas e dispositivos sob medida para a indústria."
)
MISSAO = (
    "Desenvolver soluções de ferramentaria e automação que tornem a produção "
    "dos nossos clientes mais precisa e confiável."
)
VISAO = "Ser referência em jigas e sistemas de teste para a indústria eletrônica e metal-mecânica."
OBJETIVOS = [
    "Entregar projetos com precisão e no prazo",
    "Evoluir continuamente nossas tecnologias",
    "Construir parcerias de longo prazo",
]
# ============================================================

NAVY = "#0B2250"
ASSETS = Path(__file__).parent / "assets"

st.set_page_config(
    page_title="WELCAM | Ferramentaria e Automação",
    page_icon=str(ASSETS / "logo.png"),
    layout="wide",
    initial_sidebar_state="collapsed",
)


@st.cache_resource
def img(nome: str) -> str:
    """Devolve a imagem como data URI para usar dentro do HTML."""
    caminho = ASSETS / nome
    mime = {".png": "image/png", ".webp": "image/webp", ".svg": "image/svg+xml", ".gif": "image/gif"}.get(
        caminho.suffix.lower(), "image/jpeg"
    )
    return f"data:{mime};base64," + base64.b64encode(caminho.read_bytes()).decode()


# ---------------------------------------------------------------- estilos
st.markdown(
    f"""<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700&display=swap');
html{{scroll-behavior:smooth}}
html,body,[class*="st-"],.stApp{{font-family:'Barlow',system-ui,sans-serif}}
[data-testid="stHeader"],[data-testid="stToolbar"],[data-testid="stDecoration"],footer,#MainMenu{{display:none!important}}
[data-testid="stMainBlockContainer"],.block-container{{padding:0!important;max-width:100%!important}}
[data-testid="stVerticalBlock"]{{gap:0!important}}
.stApp{{background:#fff}}
.w{{max-width:1200px;margin:0 auto;padding:88px 32px;box-sizing:border-box}}
.eyebrow{{font-size:13px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:#5A6270}}
.on-dark .eyebrow,.eyebrow.dark{{color:#AEB6C6}}
.w h2{{margin:0;font-size:42px;line-height:1.1;font-weight:700;color:{NAVY};padding:0}}
.w h3{{margin:0;padding:0;color:{NAVY}}}
.w p{{margin:0}}
.w .on-dark h3{{color:#fff}}
.sec-head{{display:flex;flex-direction:column;gap:12px;margin-bottom:40px}}
.row{{display:flex;flex-wrap:wrap;gap:24px}}
.btn{{display:inline-flex;align-items:center;min-height:52px;padding:0 30px;font-size:17px;font-weight:600;border-radius:6px;text-decoration:none!important}}
.btn.light{{background:#fff;color:{NAVY}!important}}
.btn.line{{border:1.5px solid #8A8C8F;color:#fff!important}}
.nav a{{color:{NAVY}!important;text-decoration:none!important;font-weight:500}}
.nav a:hover{{color:#5A6270!important}}
.nav a.cta{{display:inline-flex;align-items:center;min-height:44px;padding:0 22px;background:{NAVY};color:#fff!important;border-radius:6px;font-weight:600}}
.dot{{width:8px;height:8px;flex:none;margin-top:9px}}
.card{{flex:1 1 300px;min-width:0;background:#fff;border:1px solid #E3E7EE;border-radius:14px;overflow:hidden}}
.card img{{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;display:block}}
.card .b{{padding:28px;display:flex;flex-direction:column;gap:10px}}
.card h3{{font-size:24px;font-weight:700}}
.card p{{font-size:16px;line-height:1.6;color:#3A4560}}
[id]{{scroll-margin-top:12px}}
/* contato */
.st-key-contato{{background:{NAVY};padding:88px max(32px,calc((100% - 1136px)/2))}}
.st-key-hp{{position:absolute;left:-9999px;height:0;overflow:hidden}}
.st-key-formcard{{background:#fff;border-radius:14px;padding:36px}}
.st-key-formcard [data-testid="stForm"]{{border:0;padding:0}}
.st-key-formcard label p{{color:{NAVY}!important;font-weight:600;font-size:14px}}
.st-key-formcard input,.st-key-formcard textarea{{font-size:16px!important}}
.st-key-formcard [data-testid="stVerticalBlock"]{{gap:.9rem!important}}
.st-key-formcard button[kind="primaryFormSubmit"],.st-key-formcard button[kind="primary"]{{background:{NAVY};border:0;min-height:52px;font-size:17px;font-weight:600;border-radius:6px;width:100%}}
.st-key-formcard button p{{color:#fff!important}}
.st-key-formcard [data-testid="stAlert"]{{margin-top:.5rem}}
.logo-cli{{max-height:72px;max-width:180px;width:auto;height:auto;display:block}}
@media (max-width:700px){{.w h2{{font-size:32px}}.logo-cli{{max-height:52px!important;max-width:130px!important}}.logos-cli{{gap:28px 24px!important;padding:28px 16px!important}}}}
</style>""",
    unsafe_allow_html=True,
)


def lista(itens, cor_marca, cor_texto, tamanho=17):
    return "".join(
        f'<li style="display:flex;gap:12px"><span class="dot" style="background:{cor_marca}"></span>{i}</li>'
        for i in itens
    )


UL = "margin:8px 0 0;padding:0;list-style:none;display:flex;flex-direction:column;gap:12px;font-size:17px"

# ---------------------------------------------------------------- cabeçalho
st.markdown(
    f"""<div style="background:#fff;border-bottom:1px solid #E3E7EE"><div style="max-width:1200px;margin:0 auto;padding:14px 32px;box-sizing:border-box;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px">
<a href="#topo"><img src="{img('logo.png')}" alt="WELCAM Ferramentaria e Automação" style="height:72px;width:auto;display:block"></a>
<nav class="nav" style="display:flex;flex-wrap:wrap;align-items:center;gap:28px;font-size:16px"><a href="#solucoes">Soluções</a><a href="#casos">Casos</a><a href="#sobre">Sobre</a><a href="#clientes">Clientes</a><a class="cta" href="#contato">Fale conosco</a></nav>
</div></div>""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- topo
st.markdown(
    f"""<div id="topo" class="on-dark" style="background:{NAVY}"><div class="w" style="padding-top:112px;padding-bottom:112px"><div style="max-width:820px;display:flex;flex-direction:column;gap:24px">
<span class="eyebrow">Ferramentaria e Automação</span>
<h1 style="margin:0;padding:0;font-size:clamp(40px,6vw,64px);line-height:1.05;font-weight:700;color:#fff">{SLOGAN_1}<br>{SLOGAN_2}</h1>
<p style="font-size:19px;line-height:1.6;color:#D5DAE5;max-width:560px">{HERO_TEXTO}</p>
<div style="display:flex;flex-wrap:wrap;gap:16px;margin-top:8px"><a class="btn light" href="#contato">Solicitar orçamento</a><a class="btn line" href="#solucoes">Ver soluções</a></div>
</div></div></div>""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- faixa de serviços
ICO = f'width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="{NAVY}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
st.markdown(
    f"""<div style="background:#F2F4F7"><div style="max-width:1200px;margin:0 auto;padding:28px 32px;box-sizing:border-box;display:flex;flex-wrap:wrap;gap:24px">
<div style="flex:1 1 260px;display:flex;align-items:center;gap:14px"><svg {ICO}><circle cx="12" cy="12" r="9" stroke-width="3" stroke-dasharray="2.8 2.8"/><circle cx="12" cy="12" r="6.5"/><circle cx="12" cy="12" r="2.2"/></svg><span style="font-size:15px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:{NAVY}">Projetos mecânicos</span></div>
<div style="flex:1 1 260px;display:flex;align-items:center;gap:14px"><svg {ICO}><path d="M3 21h9M7 21v-5l6-8 5 3M18 11l2 3-3 1"/><circle cx="13" cy="8" r="1.4"/></svg><span style="font-size:15px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:{NAVY}">Automação industrial</span></div>
<div style="flex:1 1 260px;display:flex;align-items:center;gap:14px"><svg {ICO}><path d="M12 3l9 4.5-9 4.5-9-4.5zM3 12l9 4.5 9-4.5M3 16.5l9 4.5 9-4.5"/></svg><span style="font-size:15px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:{NAVY}">Manufatura aditiva</span></div>
</div></div>""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- duas frentes
st.markdown(
    f"""<div class="w"><div class="sec-head"><span class="eyebrow">O que fazemos</span><h2>Duas frentes, um mesmo padrão de precisão</h2></div>
<div class="row">
<div style="flex:1 1 460px;min-width:0;box-sizing:border-box;padding:40px;border-radius:14px;background:#F2F4F7;display:flex;flex-direction:column;gap:16px">
<span class="eyebrow">01 · Ferramentaria</span>
<h3 style="font-size:30px;line-height:1.15;font-weight:700">Dispositivos e ferramentais sob medida</h3>
<p style="font-size:17px;line-height:1.6;color:#3A4560">{FERRAMENTARIA_TEXTO}</p>
<ul style="{UL};color:{NAVY}">{lista(FERRAMENTARIA_ITENS, '#8A8C8F', NAVY)}</ul></div>
<div class="on-dark" style="flex:1 1 460px;min-width:0;box-sizing:border-box;padding:40px;border-radius:14px;background:{NAVY};display:flex;flex-direction:column;gap:16px">
<span class="eyebrow">02 · Automação</span>
<h3 style="font-size:30px;line-height:1.15;font-weight:700;color:#fff">Teste, inspeção e gravação automatizados</h3>
<p style="font-size:17px;line-height:1.6;color:#D5DAE5">{AUTOMACAO_TEXTO}</p>
<ul style="{UL};color:#fff">{lista(AUTOMACAO_ITENS, '#AEB6C6', '#fff')}</ul></div>
</div></div>""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- soluções
st.markdown(
    f"""<div id="solucoes" style="background:#F2F4F7"><div class="w"><div class="sec-head"><span class="eyebrow">Nossas soluções</span><h2>Jigas para cada etapa da sua produção</h2></div>
<div class="row">
<article class="card"><img src="{img('interface.jpg')}" alt="Quatro jigas de interface com conectores e travas" style="object-position:50% 68%"><div class="b"><h3>Jigas de interface</h3><p>Conectam a placa ao equipamento de teste, com conectores e travas mecânicas feitos sob medida.</p></div></article>
<article class="card"><img src="{img('teste.jpg')}" alt="Jiga de teste eletrônico com duas garras e tela touch" style="object-position:50% 62%"><div class="b"><h3>Jigas de teste eletrônico</h3><p>Teste funcional de placas com resultado de aprovado ou reprovado na tela e controle da fonte de bancada.</p></div></article>
<article class="card"><img src="{img('firmware.jpg')}" alt="Jiga de gravação de firmware com tampa transparente e tela touch" style="object-position:30% 50%"><div class="b"><h3>Jigas de gravação de firmware</h3><p>Gravam o firmware em várias placas de uma só vez, direto na linha de produção.</p></div></article>
<article class="card" style="flex:1 1 100%;display:flex;flex-wrap:wrap;align-items:stretch">
<img src="{img('inspecao.jpg')}" alt="Jiga de inspeção por câmera: câmera, notebook e painel de placas sobre a bancada" style="flex:0 1 440px;width:440px;max-width:100%;aspect-ratio:auto;object-fit:initial">
<div style="flex:1 1 360px;min-width:0;padding:48px;display:flex;flex-direction:column;justify-content:center;gap:14px"><span class="eyebrow">Inspeção</span><h3 style="font-size:30px;line-height:1.15;font-weight:700">Jigas de inspeção por câmera</h3><p style="font-size:17px;line-height:1.6;color:#3A4560">Posicionam o painel de placas diante da câmera para a inspeção visual na tela do computador.</p></div></article>
<article class="card" style="flex:1 1 100%;display:flex;flex-wrap:wrap;align-items:stretch;background:#fff">
<div style="flex:1 1 360px;min-width:0;padding:48px;display:flex;flex-direction:column;justify-content:center;gap:14px"><span class="eyebrow">Controle de temperatura</span><h3 style="font-size:30px;line-height:1.15;font-weight:700">Jiga Cage para termo retrátil</h3><p style="font-size:17px;line-height:1.6;color:#3A4560">Aplica o calor do termo retrátil com controle de temperatura e tela touch, para um resultado igual em cada peça.</p></div>
<img src="{img('jiga-cage.jpg')}" alt="Jiga Cage para termo retrátil com controle de temperatura e tela touch" style="flex:0 1 440px;width:440px;max-width:100%;aspect-ratio:auto;object-fit:initial"></article>
</div></div></div>""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- fabricação
st.markdown(
    f"""<div id="fabricacao"><div class="w"><div class="sec-head"><span class="eyebrow">Fabricação própria</span><h2>Máquinas que fazem a sua jiga</h2></div>
<div class="row">
<figure style="flex:1 1 300px;min-width:0;margin:0;display:flex;flex-direction:column;gap:12px"><img src="{img('centro-usinagem.jpg')}" alt="Centro de usinagem fresando uma placa" style="width:100%;height:300px;object-fit:cover;object-position:50% 55%;border-radius:12px;display:block"><figcaption style="font-size:16px;font-weight:600;color:{NAVY}">Centro de usinagem</figcaption></figure>
<figure style="flex:1 1 300px;min-width:0;margin:0;display:flex;flex-direction:column;gap:12px"><img src="{img('router-cnc.jpg')}" alt="Router CNC cortando um canal na placa" style="width:100%;height:300px;object-fit:cover;object-position:50% 60%;border-radius:12px;display:block"><figcaption style="font-size:16px;font-weight:600;color:{NAVY}">Router CNC</figcaption></figure>
<figure style="flex:1 1 300px;min-width:0;margin:0;display:flex;flex-direction:column;gap:12px"><img src="{img('impressora-3d.jpg')}" alt="Impressora 3D com peça impressa e placas WELCAM" style="width:100%;height:300px;object-fit:cover;object-position:50% 60%;border-radius:12px;display:block"><figcaption style="font-size:16px;font-weight:600;color:{NAVY}">Impressão 3D</figcaption></figure>
</div></div></div>""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- casos
st.markdown(
    f"""<div id="casos" style="background:#F2F4F7"><div class="w"><div class="sec-head"><span class="eyebrow">Casos</span><h2>Jigas de teste ICT e FCT</h2></div>
<div class="row">
<figure style="flex:1 1 460px;min-width:0;margin:0;display:flex;flex-direction:column;gap:12px"><img src="{img('caso-led.jpg')}" alt="Jiga de teste de placas LED com fonte de bancada" style="width:100%;height:340px;object-fit:cover;object-position:75% 50%;border-radius:12px;display:block"><figcaption style="font-size:16px;font-weight:600;color:{NAVY}">Jiga de teste de placas LED · ICT e FCT</figcaption></figure>
<figure style="flex:1 1 460px;min-width:0;margin:0;display:flex;flex-direction:column;gap:12px"><img src="{img('caso-garras.jpg')}" alt="Jiga de teste com garras de pressão sobre a placa" style="width:100%;height:340px;object-fit:cover;object-position:60% 50%;border-radius:12px;display:block"><figcaption style="font-size:16px;font-weight:600;color:{NAVY}">Jiga de teste com garras de pressão · ICT e FCT</figcaption></figure>
</div></div></div>""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- sobre
CARD_SOBRE = "flex:1 1 300px;min-width:0;box-sizing:border-box;background:#fff;border-radius:14px;padding:32px;display:flex;flex-direction:column;gap:12px"
st.markdown(
    f"""<div id="sobre"><div class="w"><div class="sec-head" style="max-width:760px;gap:16px"><span class="eyebrow">Sobre a WELCAM</span><h2>{SOBRE_TITULO}</h2><p style="font-size:18px;line-height:1.65;color:#3A4560">{SOBRE_TEXTO}</p></div>
<div class="row">
<div style="{CARD_SOBRE}"><span class="eyebrow">Missão</span><p style="font-size:18px;line-height:1.6;color:{NAVY}">{MISSAO}</p></div>
<div style="{CARD_SOBRE}"><span class="eyebrow">Visão</span><p style="font-size:18px;line-height:1.6;color:{NAVY}">{VISAO}</p></div>
<div style="{CARD_SOBRE}"><span class="eyebrow">Objetivos</span><ul style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px;font-size:17px;line-height:1.5;color:{NAVY}">{lista(OBJETIVOS, '#8A8C8F', NAVY)}</ul></div>
</div></div></div>""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- clientes
# Os logos vêm da pasta assets/clientes: um arquivo por cliente. Para incluir um cliente novo,
# basta colocar o arquivo lá (png, jpg, jpeg, webp ou svg). O nome do arquivo vira o texto
# alternativo; para mudar a ordem, comece o nome com número (01-abb.png, 02-weg.png...).
# O tamanho dos logos está na classe .logo-cli (bloco de estilos no topo).


@st.cache_data
def logos_clientes():
    pasta = ASSETS / "clientes"
    ext = {".png", ".jpg", ".jpeg", ".webp", ".svg"}
    arquivos = sorted((f for f in pasta.iterdir() if f.suffix.lower() in ext), key=lambda f: f.name.lower())
    return [(f.stem.replace("-", " ").replace("_", " "), f"clientes/{f.name}") for f in arquivos]


LOGOS_HTML = "".join(
    f'<img src="{img(arq)}" alt="{nome}" title="{nome}" class="logo-cli">'
    for nome, arq in logos_clientes()
)
st.markdown(
    f"""<div id="clientes" style="background:#F2F4F7"><div class="w" style="display:flex;flex-direction:column;align-items:center;gap:40px"><div class="sec-head" style="align-items:center;text-align:center;margin:0"><span class="eyebrow">Clientes</span><h2>Empresas que já trabalham conosco</h2></div>
<div class="logos-cli" style="width:100%;max-width:1000px;box-sizing:border-box;border:1px solid #E3E7EE;border-radius:14px;padding:40px 32px;background:#fff;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:40px 56px">{LOGOS_HTML}</div>
</div></div>""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- contato
def enviar_email(nome: str, email: str, empresa: str, mensagem: str) -> bool:
    """Envia a mensagem por SMTP usando st.secrets['email']. False se não configurado."""
    try:
        cfg = st.secrets["email"]
        usuario, senha = cfg["usuario"], cfg["senha"]
    except Exception:
        return False
    msg = EmailMessage()
    msg["Subject"] = f"[Site WELCAM] Mensagem de {nome}"
    msg["From"] = usuario
    msg["To"] = cfg.get("destino", EMAIL_CONTATO)
    msg["Reply-To"] = email
    msg.set_content(
        f"Nome: {nome}\nE-mail: {email}\nEmpresa: {empresa or '-'}\n\nMensagem:\n{mensagem}"
    )
    servidor = cfg.get("servidor", "smtpi.kinghost.net")
    porta = int(cfg.get("porta", 465))
    if porta == 465:  # SSL direto (KingHost)
        with smtplib.SMTP_SSL(servidor, porta, timeout=20) as s:
            s.login(usuario, senha)
            s.send_message(msg)
    else:  # 587 com STARTTLS (Gmail e outros)
        with smtplib.SMTP(servidor, porta, timeout=20) as s:
            s.starttls()
            s.login(usuario, senha)
            s.send_message(msg)
    return True


with st.container(key="contato"):
    st.markdown('<span id="contato"></span>', unsafe_allow_html=True)
    col_txt, col_form = st.columns([1, 1.15], gap="large")
    with col_txt:
        st.markdown(
            f"""<div class="on-dark" style="display:flex;flex-direction:column;gap:20px"><span class="eyebrow">Contato</span>
<h2 style="margin:0;padding:0;font-size:42px;line-height:1.1;font-weight:700;color:#fff">Vamos conversar sobre o seu projeto</h2>
<p style="margin:0;font-size:18px;line-height:1.6;color:#D5DAE5">Conte o que você precisa testar, gravar ou fixar. Respondemos por e-mail.</p>
<div style="display:flex;flex-direction:column;gap:6px;margin-top:8px"><span class="eyebrow">E-mail</span><a href="mailto:{EMAIL_CONTATO}" style="font-size:20px;font-weight:600;color:#fff;text-decoration:none;overflow-wrap:anywhere">{EMAIL_CONTATO}</a></div>
<div style="display:flex;flex-direction:column;gap:6px"><span class="eyebrow">Localização</span><span style="font-size:18px;color:#fff">{CIDADE}</span></div></div>""",
            unsafe_allow_html=True,
        )
    with col_form:
        with st.container(key="formcard"):
            with st.form("contato_form", clear_on_submit=False, border=False):
                nome = st.text_input("Nome *", max_chars=100)
                c1, c2 = st.columns(2)
                email = c1.text_input("E-mail *", max_chars=120)
                empresa = c2.text_input("Empresa", max_chars=120)
                mensagem = st.text_area("Mensagem *", height=140, max_chars=3000)
                st.text_input("Não preencha este campo", key="hp", label_visibility="collapsed")  # anti-spam
                enviado = st.form_submit_button("Enviar mensagem", type="primary", use_container_width=True)

            if enviado:
                agora = time.time()
                if st.session_state.get("hp"):
                    st.stop()
                if agora - st.session_state.get("ultimo_envio", 0) < 30:
                    st.warning("Aguarde alguns segundos antes de enviar outra mensagem.")
                elif not (nome.strip() and email.strip() and mensagem.strip()):
                    st.error("Preencha nome, e-mail e mensagem.")
                elif not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email.strip()):
                    st.error("Informe um e-mail válido.")
                else:
                    try:
                        if enviar_email(nome.strip(), email.strip(), empresa.strip(), mensagem.strip()):
                            st.session_state["ultimo_envio"] = agora
                            st.success("Mensagem enviada! Responderemos em breve.")
                        else:
                            st.warning(f"O envio automático ainda não está ativo. Escreva para {EMAIL_CONTATO}.")
                    except Exception as e:
                        traceback.print_exc()  # aparece em "Manage app > Logs" no Streamlit Cloud
                        st.error(f"Não foi possível enviar agora. Escreva para {EMAIL_CONTATO}.")
                        try:
                            if st.secrets["email"].get("depurar", False):
                                st.code(f"{type(e).__name__}: {e}", language=None)
                        except Exception:
                            pass

# ---------------------------------------------------------------- rodapé
st.markdown(
    f"""<div style="background:#07173A"><div style="max-width:1200px;margin:0 auto;padding:32px;box-sizing:border-box;display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;font-size:14px;line-height:1.5;color:#AEB6C6"><span>{RAZAO_SOCIAL} · CNPJ {CNPJ}</span><span>{CIDADE} · © 2026</span></div></div>""",
    unsafe_allow_html=True,
)
