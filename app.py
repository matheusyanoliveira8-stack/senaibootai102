import streamlit as st
import Chatbot as bot

st.set_page_config(page_title="matheus",page_icon="👽",layout= "centered")

st.title ("matheus👽")
st.caption( "implementacao do projeto integrador entre tecnologia de I.A generativa e sintese de voz microsoft")

# inicializacao de memoria cache
if "messages" not in st.session_state:
    st.session_state.messages = [ 
        {"role": "system","content" : "voce e um professor assistente prestativo"} ]

#rendenizar as mensagens antigas
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

#area de interacao
prompt = st.chat_input("digite qualquer duvida para o matheus..")

if prompt:
    # 1. Exibir e guardar a mensagem do usuário
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({'role': 'user', 'content': prompt})
    
    #2. Gerar a resposta do chatgpt
    with st.chat_message("assistant"):
        with st.spinner("Consultando o cérebro da IA...."):
            
            #Processamento da função de resposta da i.a
            resposta_chatbot = bot.obter_resposta_ia(st.session_state.messages)
            
            st.markdown(resposta_chatbot)
            
            bot.falar_texto(resposta_chatbot)
            
    st.session_state.messages.append({"role": "assistant","content": resposta_chatbot})
    
with st.sidebar:
##BOTÃO PARA RECONEHCER A FALA DO MICROFONE
    if st.button("🎤 Falar pelo microfone"):
        
        aviso = st.info("Estou ouvindo... Fale algo")
        
        texto_ouvido, resposta_ia = bot.conversar_por_voz(st.session_state.messages)
        
        aviso.empty()
        
        #validacao para verificar se reconheceu a fala
        if texto_ouvido:
            st.success(f"o texto foi reconhecido com sucesso")
            
            #adicionar a mensagem do usuario no chat
            st.session_state.messages.append({"role": "user", "content":texto_ouvido})
            
            #exibir a msg no chat
            with st.chat_message("user"):
                st.markdown(texto_ouvido)
                
            with st.chat_message("assistant"):
                st.markdown(resposta_ia)
                
            st.session_state.messages.append
            ({"role": "assistant","content": resposta_ia})
            
            st.rerun() #atualizar o site
            
    else:
        st.warning("nao foi possivel reconhecer nenhuma fala,tente novamente!")
        
        
    if st.button("🗑️ Limpar Conversa"):
        st.session_state.messages = [
            {'role': 'system', 'content': 'Você é um professor assistente prestativo e conciso'}
        ]
        st.rerun()