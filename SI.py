import streamlit as st

st.set_page_config(
    page_title="Atende Bem",
    page_icon="💬",
    layout="wide",
)

# Estado da sessão para guardar respostas e configurações visuais
if "respostas" not in st.session_state:
    st.session_state.respostas = {}
if "tamanho_fonte" not in st.session_state:
    st.session_state.tamanho_fonte = 18
if "alto_contraste" not in st.session_state:
    st.session_state.alto_contraste = False
if "mais_espacamento" not in st.session_state:
    st.session_state.mais_espacamento = False

# Barra lateral: opções visuais e navegação
st.sidebar.title("Acessibilidade e Módulos")

col_a, col_b, col_c = st.sidebar.columns(3)
with col_a:
    if st.button("A−", help="Diminuir letra"):
        st.session_state.tamanho_fonte = max(14, st.session_state.tamanho_fonte - 2)
with col_b:
    if st.button("A+", help="Aumentar letra"):
        st.session_state.tamanho_fonte = min(28, st.session_state.tamanho_fonte + 2)
with col_c:
    if st.button("Padrão", help="Restaurar visualização"):
        st.session_state.tamanho_fonte = 18
        st.session_state.alto_contraste = False
        st.session_state.mais_espacamento = False

st.session_state.alto_contraste = st.sidebar.toggle(
    "Alto contraste", value=st.session_state.alto_contraste
)
st.session_state.mais_espacamento = st.sidebar.toggle(
    "Mais espaçamento", value=st.session_state.mais_espacamento
)

# Estilos dinâmicos conforme escolhas do utilizador
bg_cor = "#000000" if st.session_state.alto_contraste else "#FFFDF6"
fg_cor = "#FFFFFF" if st.session_state.alto_contraste else "#1C1A14"
card_cor = "#141414" if st.session_state.alto_contraste else "#FFF2C2"
line_height = "2.0" if st.session_state.mais_espacamento else "1.6"
letter_spacing = "0.05em" if st.session_state.mais_espacamento else "normal"

st.markdown(
    f"""
    <style>
        .stApp {{
            background-color: {bg_cor};
            color: {fg_cor};
            font-size: {st.session_state.tamanho_fonte}px;
            line-height: {line_height};
            letter-spacing: {letter_spacing};
        }}
        .faixa-topo {{
            background-color: {"#000000" if st.session_state.alto_contraste else "#FFD23F"};
            color: {"#FFFF00" if st.session_state.alto_contraste else "#1C1A14"};
            padding: 2rem;
            border-radius: 10px;
            border: 2px solid {fg_cor};
            margin-bottom: 1.5rem;
        }}
        .caixa-simulacao {{
            background-color: {card_cor};
            padding: 1.2rem;
            border-radius: 8px;
            border-left: 5px solid {"#FFFF00" if st.session_state.alto_contraste else "#7A1740"};
            margin-top: 1rem;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

# Dados dos 5 módulos com simulação
MODULOS = [
    {
        "id": "atendimento",
        "numero": "Módulo 1 de 5",
        "titulo": "Atendimento ao cliente",
        "resumo": "Atender bem é resolver o problema e fazer a pessoa se sentir respeitada.",
        "topicos": [
            "Cumprimente, diga seu nome e pergunte como pode ajudar.",
            "Ouça até o fim e repita o pedido com suas palavras para confirmar.",
            "Explique o próximo passo e o prazo. Prometa só o que pode cumprir.",
            "Encerre confirmando se ficou alguma dúvida.",
        ],
        "pergunta": "Um cliente liga dizendo que o pedido está atrasado há três dias. O que você faz primeiro?",
        "opcoes": [
            {
                "texto": "Digo que o atraso é culpa da transportadora.",
                "correta": False,
                "motivo": "Transferir a culpa não resolve o problema do cliente.",
            },
            {
                "texto": "Peço desculpas, confirmo o número do pedido e consulto a situação.",
                "correta": True,
                "motivo": "Você reconhece o transtorno e começa a resolver.",
            },
            {
                "texto": "Peço que ele aguarde mais alguns dias.",
                "correta": False,
                "motivo": "Sem consultar o pedido, o cliente fica sem informação.",
            },
        ],
    },
    {
        "id": "multicanal",
        "numero": "Módulo 2 de 5",
        "titulo": "Comunicação multicanal",
        "resumo": "O cliente pode chegar por telefone, chat, e-mail, redes sociais ou presencialmente. Ele não deve ter que repetir tudo a cada troca de canal.",
        "topicos": [
            "Registre cada contato em um histórico único.",
            "No chat, use frases curtas. No e-mail, organize por assunto e prazo.",
            "Em redes sociais, leve dados pessoais para uma conversa privada.",
            "Ofereça mais de um canal, para que surdos, cegos e pessoas com outras deficiências possam escolher.",
        ],
        "pergunta": "Uma cliente comenta em uma rede social que foi cobrada duas vezes e publica o próprio CPF. Qual é a melhor resposta?",
        "opcoes": [
            {
                "texto": "Responder no comentário confirmando o CPF e o valor.",
                "correta": False,
                "motivo": "Isso expõe ainda mais os dados dela.",
            },
            {
                "texto": "Ignorar, porque rede social não é canal oficial.",
                "correta": False,
                "motivo": "O silêncio é visto por todos e a cobrança continua.",
            },
            {
                "texto": "Ocultar o comentário se possível, avisar com cuidado e continuar em mensagem privada.",
                "correta": True,
                "motivo": "Você protege os dados e mantém o atendimento.",
            },
        ],
    },
    {
        "id": "lgpd",
        "numero": "Módulo 3 de 5",
        "titulo": "Proteção de dados (LGPD)",
        "resumo": "A Lei Geral de Proteção de Dados (Lei nº 13.709/2018) regula como empresas coletam, usam, guardam e compartilham dados pessoais.",
        "topicos": [
            "Peça só os dados necessários para o atendimento.",
            "Explique para que o dado será usado.",
            "Dados de saúde, biometria, religião e origem racial são sensíveis e pedem cuidado maior.",
            "O titular pode pedir acesso, correção e, em certos casos, exclusão dos seus dados. Encaminhe o pedido ao encarregado de dados da empresa.",
        ],
        "pergunta": "Alguém liga dizendo ser marido de uma cliente e pede o endereço cadastrado dela. O que fazer?",
        "opcoes": [
            {
                "texto": "Não informar e explicar que os dados só são tratados com a própria titular ou representante autorizado.",
                "correta": True,
                "motivo": "Parentesco não dá acesso automático aos dados.",
            },
            {
                "texto": "Informar, já que é da família.",
                "correta": False,
                "motivo": "Isso pode causar um vazamento e colocar a cliente em risco.",
            },
            {
                "texto": "Informar apenas a rua, sem o número.",
                "correta": False,
                "motivo": "Dado parcial também é dado pessoal.",
            },
        ],
    },
    {
        "id": "postura",
        "numero": "Módulo 4 de 5",
        "titulo": "Postura profissional",
        "resumo": "A postura aparece no tom de voz, na pontualidade, na linguagem e no cuidado com cada pessoa.",
        "topicos": [
            "Fale com clareza, sem gírias, apelidos ou diminutivos.",
            "Com pessoa com deficiência, fale diretamente com ela, e não com o acompanhante.",
            "Pergunte antes de ajudar e espere a resposta.",
            "Se não souber, diga que vai verificar e volte com a resposta.",
        ],
        "pergunta": "Um cliente surdo chega ao balcão com uma intérprete de Libras. Como você conversa?",
        "opcoes": [
            {
                "texto": "Olho para a intérprete e pergunto o que ele quer.",
                "correta": False,
                "motivo": "A conversa é com o cliente. A intérprete faz a ponte.",
            },
            {
                "texto": "Olho para o cliente e falo diretamente com ele, em ritmo natural.",
                "correta": True,
                "motivo": "Ele é o interlocutor.",
            },
            {
                "texto": "Falo bem alto e devagar.",
                "correta": False,
                "motivo": "Gritar não ajuda e pode constranger.",
            },
        ],
    },
    {
        "id": "conflitos",
        "numero": "Módulo 5 de 5",
        "titulo": "Resolução de conflitos",
        "resumo": "Conflito não é disputa para vencer. O objetivo é baixar a tensão e achar uma solução possível.",
        "topicos": [
            "Acalme: mantenha o tom baixo e não interrompa.",
            "Reconheça: mostre que entendeu o incômodo.",
            "Proponha: ofereça opções reais, com prazo.",
            "Acompanhe: confira depois se o problema foi resolvido. Em caso de ofensa ou ameaça, chame a liderança.",
        ],
        "pergunta": "O cliente grita: “Vocês são todos incompetentes!”. Qual resposta ajuda mais?",
        "opcoes": [
            {
                "texto": "“Se continuar gritando, não vou atender.”",
                "correta": False,
                "motivo": "Começar com uma ameaça aumenta a tensão.",
            },
            {
                "texto": "“Entendo sua irritação. Quero resolver: pode me contar o que aconteceu?”",
                "correta": True,
                "motivo": "Reconhece o sentimento e leva a conversa para a solução.",
            },
            {
                "texto": "“Calma, não é para tanto.”",
                "correta": False,
                "motivo": "Minimizar o problema costuma irritar mais.",
            },
        ],
    },
]

# Cabeçalho
st.markdown(
    """
    <div class="faixa-topo">
        <h1>Atende Bem</h1>
        <p>Treinamento de atendimento para empresas. Cinco módulos curtos, cada um com uma situação para praticar.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Placar de simulações acertadas
acertos = sum(1 for v in st.session_state.respostas.values() if v.get("correta"))
st.metric("Simulações acertadas", f"{acertos} de {len(MODULOS)}")

# Menu de navegação entre módulos e secções complementares
opcoes_menu = [f"{m['numero']} — {m['titulo']}" for m in MODULOS] + [
    "Atendimento acessível",
    "Acessibilidade deste site",
]
escolha = st.sidebar.radio("Ir para:", opcoes_menu)

st.divider()

# Renderização dos módulos de simulação
indices_modulos = {f"{m['numero']} — {m['titulo']}": i for i, m in enumerate(MODULOS)}

if escolha in indices_modulos:
    modulo = MODULOS[indices_modulos[escolha]]
    st.caption(modulo["numero"])
    st.header(modulo["titulo"])
    st.write(modulo["resumo"])

    for item in modulo["topicos"]:
        st.markdown(f"- {item}")

    st.markdown('<div class="caixa-simulacao">', unsafe_allow_html=True)
    st.subheader("Simulação")
    st.write(f"**{modulo['pergunta']}**")

    textos_opcoes = [op["texto"] for op in modulo["opcoes"]]
    selecao = st.radio(
        "Escolha uma resposta:",
        textos_opcoes,
        key=f"radio_{modulo['id']}",
        index=None,
    )

    if st.button("Verificar resposta", key=f"btn_{modulo['id']}"):
        if selecao is None:
            st.warning("Selecione uma opção antes de verificar.")
        else:
            op_escolhida = next(op for op in modulo["opcoes"] if op["texto"] == selecao)
            st.session_state.respostas[modulo["id"]] = op_escolhida

    if modulo["id"] in st.session_state.respostas:
        resultado = st.session_state.respostas[modulo["id"]]
        if resultado["correta"]:
            st.success(f"Boa escolha. {resultado['motivo']}")
        else:
            st.error(f"Tente outra. {resultado['motivo']}")
    st.markdown("</div>", unsafe_allow_html=True)

elif escolha == "Atendimento acessível":
    st.header("Atendimento acessível")
    st.write(
        "A Lei Brasileira de Inclusão (Lei nº 13.146/2015) garante atendimento sem discriminação "
        "e exige sites acessíveis de empresas com sede ou representação no Brasil."
    )
    st.markdown(
        """
        - **Cegueira ou baixa visão:** identifique-se, descreva o ambiente e envie documentos que o leitor de tela consiga ler.
        - **Surdez:** ofereça atendimento por texto e, quando possível, em Libras.
        - **Deficiência física:** mantenha o caminho livre e converse na altura dos olhos.
        - **Deficiência intelectual ou autismo:** use frases diretas, dê tempo e reduza ruídos quando puder.
        - **Pessoas idosas:** explique com paciência, sem infantilizar.
        """
    )

elif escolha == "Acessibilidade deste site":
    st.header("Acessibilidade deste site")
    st.markdown(
        """
        - **Baixa visão:** letra ajustável, alto contraste e opções de leitura.
        - **Cegueira:** estrutura organizada com títulos e rótulos para leitores de tela.
        - **Surdez:** todo o conteúdo é apresentado em texto e não depende de som.
        - **Deficiência motora:** controlos acessíveis por teclado e navegação simples.
        - **Dislexia e déficit de atenção:** opção de mais espaçamento entre linhas e textos curtos.
        """
    )

st.divider()
st.caption(
    "Material educativo criado como trabalho de equipe. Para situações reais envolvendo dados pessoais, "
    "siga a política da empresa e consulte o encarregado de dados."
)
