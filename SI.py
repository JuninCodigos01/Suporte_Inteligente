import streamlit as st

# Configuração da página
st.set_page_config(
    page_title="Treinamento de Atendimento",
    page_icon="🎓",
    layout="wide"
)

# Estilização CSS simples para deixar visualmente profissional
st.markdown("""
<style>
    .main-header { font-size: 28px; font-weight: bold; color: #1E3A8A; }
    .card-cliente { background-color: #F0F4F8; padding: 15px; border-radius: 8px; border-left: 5px solid #2563EB; margin-bottom: 15px; }
    .feedback-bom { background-color: #DCFCE7; padding: 15px; border-radius: 8px; border-left: 5px solid #16A34A; }
    .feedback-ruim { background-color: #FEE2E2; padding: 15px; border-radius: 8px; border-left: 5px solid #DC2626; }
</style>
""", unsafe_allow_html=True)

# Título Principal
st.markdown('<div class="main-header">🎓 Portal de Treinamento e Padrão de Atendimento</div>', unsafe_allow_html=True)
st.write("Bem-vindo! Selecione o módulo desejado na barra lateral para praticar suas habilidades de atendimento.")

# Sidebar de Navegação
menu = st.sidebar.radio("Navegação", ["Simulador de Cenários", "Manual de Boas Práticas"])

# ---------------------------------------------------------
# MÓDULO 1: SIMULADOR DE CENÁRIOS
# ---------------------------------------------------------
if menu == "Simulador de Cenários":
    st.subheader("🎯 Simulador de Situações Reais")
    st.info("Escolha uma situação abaixo e selecione a melhor abordagem de atendimento.")

    # Banco de Cenários Genéricos
    cenarios = {
        "Cenário 1: Cliente Muito Irritado por Atraso": {
            "fala_cliente": "Vocês prometeram que meu pedido chegaria ontem! Isso é um absurdo, quero meu dinheiro de volta agora!",
            "opcoes": {
                "A": "Senhor, não precisa gritar. O atraso não é culpa minha, vou verificar o sistema.",
                "B": "Compreendo perfeitamente sua insatisfação e peço desculpas pelo transtorno. Vou verificar a situação do seu pedido imediatamente para resolvermos isso agora.",
                "C": "O prazo de entrega consta nos termos do site. O senhor leu as regras antes de comprar?"
            },
            "correta": "B",
            "explicacao": "A opção B valida o sentimento do cliente (empatia), mantém o tom profissional, pede desculpas em nome da empresa e foca na solução imediata sem buscar culpados."
        },
        "Cenário 2: Cliente Solicitando Desconto Não Autorizado": {
            "fala_cliente": "Achei o valor um pouco alto. Se eu fechar agora, você consegue me dar 20% de desconto no PIX?",
            "opcoes": {
                "A": "Infelizmente não posso dar esse desconto. Nossos preços são fixos e já estão no limite.",
                "B": "Não dá, mas se quiser pode parcelar no cartão.",
                "C": "Entendo que esteja buscando o melhor custo-benefício! Para pagamento via PIX, nosso limite máximo de desconto é 5%, mas posso te mostrar opções com benefícios equivalentes."
            },
            "correta": "C",
            "explicacao": "A opção C destaca valor em vez de apenas dizer 'não', sugere a alternativa real que a empresa permite e mantém a negociação amigável."
        },
        "Cenário 3: Atendente Não Sabe Responder a Dúvida": {
            "fala_cliente": "Esse produto/serviço tem garantia contra danos causados por água?",
            "opcoes": {
                "A": "Acho que tem sim, pode comprar sem medo.",
                "B": "Eu não sei te dizer isso agora porque sou novo aqui.",
                "C": "Essa é uma excelente pergunta. Para lhe passar a informação 100% correta, vou checar esse detalhe específico na nossa ficha técnica com o suporte. Um momento, por favor."
            },
            "correta": "C",
            "explicacao": "A opção C demonstra transparência, transmite segurança ao cliente e evita passar informações erradas (passar a informação errada é pior do que pedir um momento)."
        }
    }

    # Seleção do Cenário
    cenario_selecionado = st.selectbox("Selecione a Situação:", list(cenarios.keys()))
    dados_cenario = cenarios[cenario_selecionado]

    # Exibição do Cliente
    st.markdown(f"""
    <div class="card-cliente">
        <strong>🗣️ Cliente diz:</strong><br>
        <em>"{dados_cenario['fala_cliente']}"</em>
    </div>
    """, unsafe_allow_html=True)

    # Escolha da Resposta
    resposta = st.radio(
        "Qual é a sua conduta como atendente?",
        list(dados_cenario['opcoes'].keys()),
        format_func=lambda x: f"Opção {x}: {dados_cenario['opcoes'][x]}"
    )

    # Botão de Validação
    if st.button("Confirmar Resposta"):
        if resposta == dados_cenario['correta']:
            st.success("✅ Excelente abordagem!")
            st.markdown(f"""
            <div class="feedback-bom">
                <strong>Análise de Atendimento:</strong><br>
                {dados_cenario['explicacao']}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.error("❌ Abordagem Inadequada")
            st.markdown(f"""
            <div class="feedback-ruim">
                <strong>Por que esta resposta não é ideal?</strong><br>
                {dados_cenario['explicacao']}
            </div>
            """, unsafe_allow_html=True)

# ---------------------------------------------------------
# MÓDULO 2: MANUAL DE BOAS PRÁTICAS
# ---------------------------------------------------------
elif menu == "Manual de Boas Práticas":
    st.subheader("📚 Guia Rápido de Padrão de Atendimento")
    st.write("Consulte as diretrizes gerais de comunicação com os clientes.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🟢 O que SEMPRE fazer")
        st.markdown("""
        * **Pratique escuta ativa:** Deixe o cliente concluir a fala sem interrupções.
        * **Personalize o contato:** Use o nome do cliente durante a conversa.
        * **Foque na solução:** Apresente o que pode ser feito, evitando focar no problema.
        * **Mantenha clareza:** Evite termos técnicos excessivos ou gírias.
        """)

    with col2:
        st.markdown("### 🔴 O que NUNCA fazer")
        st.markdown("""
        * **Usar frases proibidas:** *"Isso não é comigo"*, *"É a regra da empresa"*, *"O senhor entendeu errado"*.
        * **Culpar colegas ou setores:** O cliente enxerga a empresa como um todo.
        * **Levar para o lado pessoal:** Clientes irritados estão insatisfeitos com a situação, não com você.
        * **Deixar sem resposta:** Sempre informe o tempo estimado se precisar consultar algo.
        """)
