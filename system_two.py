import customtkinter as ctk
import json
import os

# Configuração aparência
ctk.set_appearance_mode("dark")

ARQUIVO_USUARIOS = "usuarios.json"


# ---------- Funções de dados (salvar/carregar usuários) ----------

def carregar_usuarios():
    if not os.path.exists(ARQUIVO_USUARIOS):
        return {}
    with open(ARQUIVO_USUARIOS, "r", encoding="utf-8") as f:
        return json.load(f)


def salvar_usuarios(usuarios):
    with open(ARQUIVO_USUARIOS, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)


# ---------- Funções de funcionalidades ----------

def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    usuarios = carregar_usuarios()

    if usuario in usuarios and usuarios[usuario] == senha:
        resultado_login.configure(text="Login bem-sucedido!", text_color="green")
    else:
        resultado_login.configure(text="Usuário ou senha incorretos.", text_color="red")


def cadastrar_usuario():
    usuario = campo_usuario_cad.get()
    senha = campo_senha_cad.get()

    if usuario == "" or senha == "":
        resultado_cadastro.configure(text="Preencha todos os campos.", text_color="red")
        return

    usuarios = carregar_usuarios()

    if usuario in usuarios:
        resultado_cadastro.configure(text="Usuário já existe.", text_color="red")
        return

    usuarios[usuario] = senha
    salvar_usuarios(usuarios)
    resultado_cadastro.configure(text="Cadastro realizado com sucesso!", text_color="green")
    campo_usuario_cad.delete(0, "end")
    campo_senha_cad.delete(0, "end")


def mostrar_tela_login():
    frame_cadastro.pack_forget()
    frame_login.pack(pady=20, padx=20, fill="both", expand=True)


def mostrar_tela_cadastro():
    frame_login.pack_forget()
    frame_cadastro.pack(pady=20, padx=20, fill="both", expand=True)


# ---------- Janela principal ----------

app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('320x420')

# ---------- Tela de Login ----------

frame_login = ctk.CTkFrame(app)

label_usuario = ctk.CTkLabel(frame_login, text="Usuário:")
label_usuario.pack(pady=10)

campo_usuario = ctk.CTkEntry(frame_login, placeholder_text="Digite seu usuário")
campo_usuario.pack(pady=10)

label_senha = ctk.CTkLabel(frame_login, text="Senha:")
label_senha.pack(pady=10)

campo_senha = ctk.CTkEntry(frame_login, placeholder_text="Digite sua senha", show="*")
campo_senha.pack(pady=10)

botao_login = ctk.CTkButton(frame_login, text="Login", command=validar_login)
botao_login.pack(pady=10)

resultado_login = ctk.CTkLabel(frame_login, text="")
resultado_login.pack(pady=10)

link_cadastro = ctk.CTkButton(
    frame_login, text="Não tem conta? Cadastre-se",
    fg_color="transparent", hover=False,
    command=mostrar_tela_cadastro
)
link_cadastro.pack(pady=10)

# ---------- Tela de Cadastro ----------

frame_cadastro = ctk.CTkFrame(app)

label_usuario_cad = ctk.CTkLabel(frame_cadastro, text="Novo usuário:")
label_usuario_cad.pack(pady=10)

campo_usuario_cad = ctk.CTkEntry(frame_cadastro, placeholder_text="Escolha um usuário")
campo_usuario_cad.pack(pady=10)

label_senha_cad = ctk.CTkLabel(frame_cadastro, text="Nova senha:")
label_senha_cad.pack(pady=10)

campo_senha_cad = ctk.CTkEntry(frame_cadastro, placeholder_text="Escolha uma senha", show="*")
campo_senha_cad.pack(pady=10)

botao_cadastrar = ctk.CTkButton(frame_cadastro, text="Cadastrar", command=cadastrar_usuario)
botao_cadastrar.pack(pady=10)

resultado_cadastro = ctk.CTkLabel(frame_cadastro, text="")
resultado_cadastro.pack(pady=10)

link_login = ctk.CTkButton(
    frame_cadastro, text="Já tem conta? Fazer login",
    fg_color="transparent", hover=False,
    command=mostrar_tela_login
)
link_login.pack(pady=10)

# Começa mostrando a tela de login
mostrar_tela_login()

# Iniciar a aplicação
app.mainloop()