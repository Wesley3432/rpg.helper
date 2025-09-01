import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

class RPGApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Cadastro do Personagem")
        self.root.geometry("400x500")

        # Variáveis
        self.nome_var = tk.StringVar()
        self.hp_var = tk.IntVar()
        self.sanidade_var = tk.IntVar()
        self.foto_path = None

        # Elementos da tela
        tk.Label(root, text="Nome do Personagem:").pack(pady=5)
        tk.Entry(root, textvariable=self.nome_var).pack(pady=5)

        tk.Label(root, text="HP Total:").pack(pady=5)
        tk.Entry(root, textvariable=self.hp_var).pack(pady=5)

        tk.Label(root, text="Sanidade Total:").pack(pady=5)
        tk.Entry(root, textvariable=self.sanidade_var).pack(pady=5)

        tk.Button(root, text="Escolher Foto", command=self.escolher_foto).pack(pady=10)
        self.label_foto = tk.Label(root)
        self.label_foto.pack(pady=5)

        tk.Button(root, text="Continuar", command=self.abrir_segunda_tela).pack(pady=20)

    def escolher_foto(self):
        self.foto_path = filedialog.askopenfilename(filetypes=[("Imagens", "*.png;*.jpg;*.jpeg;*.gif")])
        if self.foto_path:
            img = Image.open(self.foto_path)
            img = img.resize((150, 150))
            img = ImageTk.PhotoImage(img)
            self.label_foto.config(image=img)
            self.label_foto.image = img

    def abrir_segunda_tela(self):
        if not self.nome_var.get() or not self.hp_var.get() or not self.sanidade_var.get():
            messagebox.showerror("Erro", "Preencha todos os campos!")
            return

        self.root.withdraw()  # Oculta a primeira janela

        segunda = tk.Toplevel()
        segunda.title(f"{self.nome_var.get()} - Status")
        segunda.geometry("400x500")

        # Variáveis de status
        self.hp_atual = self.hp_var.get()
        self.sanidade_atual = self.sanidade_var.get()

        tk.Label(segunda, text=f"Nome: {self.nome_var.get()}").pack(pady=5)
        self.label_hp = tk.Label(segunda, text=f"HP: {self.hp_atual}/{self.hp_var.get()}")
        self.label_hp.pack(pady=5)
        self.label_sanidade = tk.Label(segunda, text=f"Sanidade: {self.sanidade_atual}/{self.sanidade_var.get()}")
        self.label_sanidade.pack(pady=5)

        # Foto
        if self.foto_path:
            img = Image.open(self.foto_path)
            img = img.resize((150, 150))
            img = ImageTk.PhotoImage(img)
            label_img = tk.Label(segunda, image=img)
            label_img.image = img
            label_img.pack(pady=10)

        # Entrada para alterar HP e sanidade
        tk.Label(segunda, text="Digite alteração de HP/Sanidade (ex: -5 ou 10):").pack(pady=5)
        self.entrada = tk.Entry(segunda)
        self.entrada.pack(pady=5)

        tk.Button(segunda, text="Aplicar", command=self.atualizar_status).pack(pady=10)

    def atualizar_status(self):
        try:
            valor = int(self.entrada.get())
        except ValueError:
            messagebox.showerror("Erro", "Digite um número válido!")
            return

        # Atualiza HP e sanidade (para simplificação, altera ambos)
        self.hp_atual += valor
        self.sanidade_atual += valor

        # Mantém limi