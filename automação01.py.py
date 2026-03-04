#importações
import pyautogui
import time
#tempo de ação
pyautogui.PAUSE = 2.0
 
#codigos que eu usei
    #pyautogui.click -> clicar
    #pyautogui.write -> escrever um texto
    #pyautogui.press -> aperta uma tecla
    #pyautogui.hotkey -> aperta um atalho

#passo 1: navegador e acessar a sistema da empresa
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

time.sleep(3)

#passo 2: loguin 
pyautogui.click(x=718, y=377)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.click(x=715, y=471)
pyautogui.write("sua senha muito muito muito dificilima")
pyautogui.press("tab")
pyautogui.press("enter")

time.sleep(3)
 
 
 
#passo 3: ler arquivos/produtos da empresa

import pandas #importação

tabela = pandas.read_csv(r"C:\\Users\carlo\Documents\Downloads\produtos.csv")
print(tabela)

#passo 4: cadastrar produtos no sistema 
for linha in tabela.index:

    pyautogui.click(x=701, y=263)
    
    codigo = tabela.loc[linha, "codigo"]
    
    pyautogui.write(" MOLO000251")
    pyautogui.press("tab")
    
    marca = tabela.loc[linha, "marca"]
    
    pyautogui.write(" Logitech")
    pyautogui.press("tab")
    
    tipo = tabela.loc[linha, "tipo"]
    
    pyautogui.write("mause")
    pyautogui.press("tab")
    
    categoria = tabela.loc[linha, "categoria"]
    
    pyautogui.write("NaN")
    pyautogui.press("tab")
    
    preco = tabela.loc[linha, "preco_unitario"]
    
    pyautogui.write("produto")
    pyautogui.press("tab")
    
    custo = tabela.loc[linha, "custo"]
    
    pyautogui.write("100")
    pyautogui.press("tab")
    
    obs = tabela.loc[linha, "obs"]

    pyautogui.write("nada")
    pyautogui.press("tab")
    pyautogui.press("enter")
    
    pyautogui.scroll(5000)
    
    #fim da minha automação
