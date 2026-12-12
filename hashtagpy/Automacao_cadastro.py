import pyautogui
import time
import pandas as pd 

# Passo 1: Entrar no sistema da empresTestea - https://dlp.hashtagtreinamentos.com/python/intensivao/login
# pyautogui.click, pyautogui.press, pyautogui.write, pyautogui.hotkey(combinação de teclas), 
# pyautogui.PAUSE = 0.3,pyautogui.position(), pyautogui.scroll(-100)

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

# Site
time.sleep(0.5)
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

# Passo 2: Fazer Login
time.sleep(1)
pyautogui.click(x=644, y=458)
pyautogui.write("Teste")
pyautogui.press("tab")
#pyautogui.click(x=660, y=569)
pyautogui.write("daafafqwqr")
pyautogui.press("enter")
time.sleep(2)

# Passo 3: Importar base de dados
tabela = pd.read_csv("produtos.csv")
#print(tabela)

# Passo 4: Cadastrar 1 produto
# Passo 5: Repetir passo 4 até todos a base de dados estiver cadastrada
pyautogui.click(x=628, y=308)

for linha in tabela.index:
    codigo = tabela.loc[linha, "codigo"]
    marca = tabela.loc[linha, "marca"]
    tipo = tabela.loc[linha, "tipo"]
    categoria = tabela.loc[linha, "categoria"]
    preco_unitario = tabela.loc[linha, "preco_unitario"]
    custo = tabela.loc[linha, "custo"]
    obs = tabela.loc[linha, "obs"]

    pyautogui.write(codigo)
    pyautogui.press("tab")
    pyautogui.write(marca)
    pyautogui.press("tab")
    pyautogui.write(tipo)
    pyautogui.press("tab")
    pyautogui.write(str(categoria))
    pyautogui.press("tab")
    pyautogui.write(str(preco_unitario))
    pyautogui.press("tab")
    pyautogui.write(str(custo))
    pyautogui.press("tab")

    if pd.notna(obs):
        pyautogui.write(str(obs))

    pyautogui.press("tab")
    pyautogui.press("enter")

    pyautogui.scroll(1000)
    pyautogui.click(x=628, y=308)
    

