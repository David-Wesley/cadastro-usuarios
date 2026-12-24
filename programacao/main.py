import tkinter as tk;

def saudar():
    nome = entrada.get().strip()
    if nome:
        resultado.config(text=f'E ai, {nome}!')
    else:
        resultado.config(text='Por favor, digite seu nome.')


janela = tk. Tk()
janela.title('SAUDAÇÃO')
janela.geometry('720x420')

tk.Label(janela, text='Qual é o seu nome?').pack(pady=(16, 4))

entrada =  tk.Entry(janela, width=30)
entrada.pack()

tk.Button(janela, text='Confirmar', command=saudar).pack(pady=10)

resultado = tk.Label(janela, text='')
resultado.pack()

janela.mainloop()
