import streamlit as st
from crud import criar_aluno, atualizar_alunos, deletar_aluno

st.set_page_config(page_title="Gerenciamento de alunos", page_icon="🖥")

st.title("Sistema de alunos com postgreSQL")
menu = st.sidebar.radio("Menu",["Criar", "Listar", "Atualizar", "Deletar"])

if menu == "Criar":
    st.subheader("Criar aluno➕")
    nome = st.text_input("Nome")
    idade = st.number_input("Idade", min_value=14, step=1)
    if st.button("Cadastrar"):
        if nome.strip() != "":
            criar_aluno(nome, idade)
            st.success(F"Aluno {nome} foi cadastrado")
        else:
            st.warning("O campo não pode estar vazio")
