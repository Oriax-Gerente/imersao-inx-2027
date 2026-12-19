import streamlit as st

st.set_page_config(
    page_title="Imersão Online 2027 — EMCCAMP INX",
    page_icon="🟢",
    layout="centered",
)

# ==========================================
# CONFIGURAÇÕES RÁPIDAS (EDITE AQUI)
# ==========================================
GOOGLE_FORMS_URL = "https://forms.gle/QxZZc6a7NVBmymgT9"
INFO_ENCONTRO = "Próxima turma • Encontro online de 25 min (Google Meet)"

# ==========================================
# CSS — PADRÃO VISUAL EMCCAMP INX
# ==========================================
st.markdown(
    """
    <style>
        /* Fundo geral claro */
        .stApp {
            background-color: #F4F6F4;
            color: #111111;
            font-family: 'Segoe UI', Roboto, Arial, sans-serif;
        }
        /* Espaçamento do topo para não cortar a logo */
        .block-container {
            padding-top: 3.2rem;
            padding-bottom: 2.5rem;
            max-width: 780px;
        }
        /* Topo / Marca */
        .inx-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 12px;
            margin-bottom: 1.2rem;
            padding-bottom: 0.8rem;
            border-bottom: 3px solid #0B8A00;
        }
        .inx-logo {
            line-height: 0.95;
        }
        .inx-logo .emccamp {
            color: #0B8A00;
            font-weight: 900;
            font-size: 1.35rem;
            letter-spacing: 1px;
            display: block;
        }
        .inx-logo .inx {
            color: #1E201E;
            font-weight: 900;
            font-size: 2.2rem;
            letter-spacing: 2px;
            display: block;
        }
        .inx-badge {
            background: #FFFFFF;
            border: 2px solid #0B8A00;
            border-radius: 50px;
            padding: 6px 14px;
            font-size: 0.82rem;
            font-weight: 800;
            color: #1E201E;
            text-transform: uppercase;
        }
        /* Card Principal Escuro (Hero) */
        .inx-hero {
            background: linear-gradient(135deg, #1E201E 0%, #2A2E2A 100%);
            border-left: 8px solid #9BFF00;
            border-radius: 18px;
            padding: 1.8rem 1.6rem;
            color: #FFFFFF;
            box-shadow: 0 10px 24px rgba(0, 0, 0, 0.16);
            margin-bottom: 1.2rem;
        }
        .inx-hero-kicker {
            font-size: 0.9rem;
            font-weight: 700;
            color: #FFFFFF;
            letter-spacing: 1px;
            text-transform: uppercase;
            margin-bottom: 0.25rem;
        }
        .inx-hero-title {
            font-size: 2.1rem;
            font-weight: 900;
            color: #9BFF00;
            line-height: 1.1;
            margin: 0 0 0.6rem 0;
            text-transform: uppercase;
        }
        .inx-hero-sub {
            font-size: 1.02rem;
            color: #F1F5F1;
            line-height: 1.45;
            margin: 0;
        }
        .inx-hero-meta {
            margin-top: 1rem;
            display: inline-block;
            background: rgba(155, 255, 0, 0.14);
            border: 1px solid #9BFF00;
            color: #9BFF00;
            font-weight: 700;
            font-size: 0.88rem;
            padding: 6px 14px;
            border-radius: 50px;
        }
        /* Pílula de título dos cards */
        .inx-pill {
            display: inline-block;
            background: #0B8A00;
            color: #FFFFFF;
            font-weight: 800;
            font-size: 0.92rem;
            padding: 7px 18px;
            border-radius: 50px;
            text-transform: uppercase;
            margin-bottom: -14px;
            position: relative;
            z-index: 2;
            margin-left: 12px;
            box-shadow: 0 4px 10px rgba(11, 138, 0, 0.25);
        }
        /* Card Claro */
        .inx-card-light {
            background: #FFFFFF;
            border-radius: 16px;
            padding: 1.6rem 1.2rem 1.2rem 1.2rem;
            border: 1px solid #DCE3DC;
            box-shadow: 0 6px 16px rgba(0, 0, 0, 0.06);
            height: 100%;
        }
        .inx-card-light ul {
            list-style: none;
            padding-left: 0;
            margin: 0;
        }
        .inx-card-light li {
            margin-bottom: 0.75rem;
            font-size: 0.95rem;
            color: #1E201E;
            font-weight: 600;
            display: flex;
            align-items: flex-start;
            gap: 8px;
        }
        /* Card Escuro */
        .inx-card-dark {
            background: #1E201E;
            border-radius: 16px;
            padding: 1.6rem 1.2rem 1.2rem 1.2rem;
            color: #FFFFFF;
            box-shadow: 0 6px 16px rgba(0, 0, 0, 0.14);
            height: 100%;
        }
        .inx-card-dark ul {
            list-style: none;
            padding-left: 0;
            margin: 0;
        }
        .inx-card-dark li {
            margin-bottom: 0.75rem;
            font-size: 0.95rem;
            color: #FFFFFF;
            display: flex;
            align-items: flex-start;
            gap: 8px;
        }
        .hl-lime {
            color: #9BFF00;
            font-weight: 800;
        }
        /* Botão CTA Verde Vibrante (Link Button) */
        .inx-cta-wrap {
            margin-top: 1.5rem;
            text-align: center;
        }
        a.inx-cta-btn {
            display: block;
            width: 100%;
            background: linear-gradient(180deg, #16C60C 0%, #0B8A00 100%);
            color: #FFFFFF !important;
            text-decoration: none !important;
            font-weight: 900;
            font-size: 1.25rem;
            letter-spacing: 0.5px;
            text-transform: uppercase;
            padding: 1rem 1.5rem;
            border-radius: 50px;
            border: 3px solid #9BFF00;
            box-shadow: 0 8px 20px rgba(11, 138, 0, 0.35);
            transition: transform 0.15s ease;
        }
        a.inx-cta-btn:hover {
            transform: scale(1.015);
            background: linear-gradient(180deg, #1AE00E 0%, #0D9E00 100%);
        }
        .inx-note {
            text-align: center;
            font-size: 0.85rem;
            color: #444A44;
            margin-top: 0.8rem;
            line-height: 1.4;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# CABEÇALHO
# ==========================================
st.markdown(
    """
    <div class="inx-header">
        <div class="inx-logo">
            <span class="emccamp">EMCCAMP</span>
            <span class="inx">INX</span>
        </div>
        <div class="inx-badge">📍 Atuação em São Paulo</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# HERO (BANNER PRINCIPAL)
# ==========================================
st.markdown(
    f"""
    <div class="inx-hero">
        <div class="inx-hero-kicker">Imersão Online Gratuita • 2027</div>
        <div class="inx-hero-title">A Matemática do HIS-1 e HIS-2 em SP</div>
        <p class="inx-hero-sub">
            No ritmo acelerado do <strong>Minha Casa, Minha Vida</strong>, a maioria dos erros
            não acontece por falta de conhecimento, mas na correria do dia a dia — ao confundir
            faixas, enquadramentos e regras de crédito. Veja na prática como ganhar velocidade e
            evitar perder vendas.
        </p>
        <div class="inx-hero-meta">⏱️ {INFO_ENCONTRO}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# DOIS CARDS LADO A LADO (PADRÃO DO BANNER)
# ==========================================
col1, col2 = st.columns(2, gap="medium")

with col1:
    st.markdown(
        """
        <div class="inx-pill">O que você vai ver:</div>
        <div class="inx-card-light">
            <ul>
                <li>🟢 <span>Enquadramento rápido entre <strong>HIS-1, HIS-2</strong> e popular ao médio padrão</span></li>
                <li>🟢 <span>Principais erros de aprovação na correria do atendimento</span></li>
                <li>🟢 <span>Como organizar fluxo de pagamento com clareza para o cliente</span></li>
                <li>🟢 <span>Aberto para quem já atua com CRECI, TTI ou quer conhecer o mercado</span></li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
        <div class="inx-pill">Parceria Comercial:</div>
        <div class="inx-card-dark">
            <ul>
                <li>✅ <span>Nos <span class="hl-lime">5 MINUTOS FINAIS</span>, apresentamos nosso modelo de parceria</span></li>
                <li>✅ <span>Empreendimentos ativos em <span class="hl-lime">TODA SÃO PAULO</span></span></li>
                <li>✅ <span>Suporte técnico, mesa de crédito e <span class="hl-lime">ESTRUTURA PRONTA</span></span></li>
                <li>✅ <span>Plano real de <span class="hl-lime">CRESCIMENTO PROFISSIONAL</span> para 2027</span></li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ==========================================
# BOTÃO CTA (ABRE O GOOGLE FORMS)
# ==========================================
st.markdown(
    f"""
    <div class="inx-cta-wrap">
        <a class="inx-cta-btn" href="{GOOGLE_FORMS_URL}" target="_blank" rel="noopener noreferrer">
            GARANTIR MINHA VAGA AGORA ›
        </a>
        <div class="inx-note">
            Ao confirmar sua inscrição, nossa gerência enviará a confirmação e o link exclusivo
            do Google Meet no seu WhatsApp <strong>1 hora antes</strong> do encontro.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)