
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

navegador = webdriver.Chrome()
navegador.get("https://game-selenium.netlify.app/")
navegador.maximize_window() 

# Entrar no Site # 
navegador.find_element(By.XPATH, "//*[contains(text(), 'Iniciar Novo Jogo')]").click()

# Minigame 1 #

x = 0
y = 0

while x < 57:
    navegador.find_element(By.ID, "btnDireita").click()
    x += 1
while y < 14:
    navegador.find_element(By.ID, "btnBaixo").click()
    y += 1

if x == 57 and y == 14:
    navegador.find_element(By.ID, "missao1").click()
    print('Jogo 1 Concluido')
    navegador.find_element(By.XPATH, "//*[contains(text(), 'Ir para missão 2')]").click()
else:
    print('Erro')

# Minigame 2 #

navegador.find_element(By.ID, "olaf1").click() 
navegador.find_element(By.ID, "olaf2").click()   
navegador.find_element(By.ID, "olaf3").click()   
navegador.find_element(By.ID, "olaf4").click()   
navegador.find_element(By.ID, "olaf5").click()   
print('Jogo 2 Completo!')
navegador.find_element(By.ID, "missao2").click()  
navegador.find_element(By.XPATH, "//*[contains(text(), 'Ir para Missão 3')]").click()
# Minigame 3 #

# esq, dir, cima, baixo

esquerda = 0
cima = 0
baixo = 0 

while esquerda < 19:
    navegador.find_element(By.ID, "esq").click()   
    esquerda += 1
    if esquerda == 19:
        while cima < 7:
            navegador.find_element(By.ID, "cima").click()
            cima += 1
            if cima == 7:
                esquerda = 0
                while esquerda < 110:
                    navegador.find_element(By.ID, "esq").click()
                    esquerda += 1
                
if esquerda == 110: 
    print('Jogo 3 Completo!')
    navegador.find_element(By.ID, "missao3").click()
    navegador.find_element(By.XPATH, "//*[contains(text(), 'Ir para Missão 4')]").click()
    
# Minigame 4 #

entradas = 0

lista = [
    ["001", "Intel", "i5-10400", "CPU", "1200", "900", "10ª geração"],
    ["002", "AMD", "Ryzen 5 5600", "CPU", "1100", "850", "AM4"],
    ["003", "NVIDIA", "RTX 3060", "GPU", "2500", "2000", "12GB"],
    ["004", "AMD", "RX 6600", "GPU", "1800", "1400", "8GB"],
    ["005", "Kingston", "16GB", "RAM", "300", "200", "DDR4"],
    ["006", "Corsair", "32GB", "RAM", "600", "450", "DDR4"],
    ["007", "Samsung", "1TB", "SSD", "500", "350", "NVMe"],
    ["008", "WD", "500GB", "SSD", "300", "200", "SATA"],
    ["009", "Corsair", "600W", "Fonte", "400", "280", "80 Plus"],
    ["010", "ASUS", "B450", "Placa-mãe", "700", "500", "AM4"]
]



for codigo, marca, tipo, categoria, preco, custo, obs in lista:
    navegador.find_element(By.ID, "codigo").send_keys(codigo)
    navegador.find_element(By.ID, "marca").send_keys(marca)
    navegador.find_element(By.ID, "tipo").send_keys(tipo)
    navegador.find_element(By.ID, "categoria").send_keys(categoria)
    navegador.find_element(By.ID, "preco").send_keys(preco)
    navegador.find_element(By.ID, "custo").send_keys(custo)
    navegador.find_element(By.ID, "obs").send_keys(obs)
    navegador.find_element(By.XPATH, "//*[contains(text(), 'Cadastrar')]").click()
    entradas += 1
    if entradas == 10:
        print('Jogo 4 Completo!')
        navegador.find_element(By.ID, "missao4").click()   
        navegador.find_element(By.XPATH, "//*[contains(text(), 'Missão 5')]").click()

# Minigame 5 #

entrada_game_2 = 0 

lista_dois = usuarios = [
    ["user01", "João Silva", "joao@gmail.com", "123456", "10/05/1990", "48999999999", "Florianopolis", "SC", "admin"],
    ["user02", "Maria Souza", "maria@gmail.com", "654321", "20/08/1995", "48988888888", "Sao Jose", "SC", "user"],
    ["user03", "Pedro Lima", "pedro@gmail.com", "111111", "15/02/1988", "48977777777", "Palhoca", "SC", "suporte"],
    ["user04", "Ana Costa", "ana@gmail.com", "222222", "30/11/1992", "48966666666", "Biguacu", "SC", "teste"],
    ["user05", "Lucas Rocha", "lucas@gmail.com", "333333", "01/01/2000", "48955555555", "Curitiba", "PR", "dev"]
]

for user, nome, email, senha, data, numero, cidade, estado, observacao in lista_dois:
    navegador.find_element(By.ID, "login").send_keys(user)
    navegador.find_element(By.ID, "nome").send_keys(nome)
    navegador.find_element(By.ID, "email").send_keys(email)
    navegador.find_element(By.ID, "senha").send_keys(senha)
    navegador.find_element(By.ID, "dataNascimento").send_keys(data)
    navegador.find_element(By.ID, "telefone").send_keys(numero)
    navegador.find_element(By.ID, "cidade").send_keys(cidade)
    navegador.find_element(By.ID, "estado").send_keys(estado)
    navegador.find_element(By.ID, "obs").send_keys(observacao)
    navegador.find_element(By.XPATH, "//*[contains(text(), 'Cadastrar')]").click()
    entrada_game_2 += 1
    if entrada_game_2 == 5:
        print('Jogo 5 Completo!')
        navegador.find_element(By.ID, "missao5").click()
        navegador.find_element(By.ID, "btnProxima").click()

# Minigame 6 #

#Criar Conta
navegador.find_element(By.ID, "btnIrCriar").click()
time.sleep(1)
navegador.find_element(By.ID, "createEmail").send_keys('Email@gmail.com')
navegador.find_element(By.ID, "createSenha").send_keys('12345')
navegador.find_element(By.ID, "btnRegistrar").click()
alert = navegador.switch_to.alert
alert.accept()

#Logar com a Conta
navegador.find_element(By.ID, "loginEmail").send_keys('Email@gmail.com')
navegador.find_element(By.ID, "loginSenha").send_keys('12345')
navegador.find_element(By.ID, "btnLogin").click()
print('Jogo 6 Completo!')
navegador.find_element(By.ID, "missao6").click()
navegador.find_element(By.XPATH, "//*[contains(text(), 'Ir para Missão 7')]").click()

# Minigame 7 *

navegador.find_element(By.ID, "btnStart").click()

navegador.find_element(By.ID, "soco1").click()
navegador.find_element(By.ID, "soco2").click()
navegador.find_element(By.ID, "soco3").click()
navegador.find_element(By.ID, "soco4").click()
navegador.find_element(By.ID, "soco5").click()
navegador.find_element(By.ID, "soco6").click()
navegador.find_element(By.ID, "soco7").click()
navegador.find_element(By.ID, "soco8").click()
navegador.find_element(By.ID, "soco9").click()
navegador.find_element(By.ID, "soco10").click()
navegador.find_element(By.ID, "btnFinalizar").click()
navegador.find_element(By.ID, "missao7").click()
alert = navegador.switch_to.alert
alert.accept()
print('Jogo 7 Completo!')

# Minigame 8 *

navegador.find_element(By.ID, "cartao").send_keys('123342432')
navegador.find_element(By.ID, "senha").send_keys('12345')
navegador.find_element(By.ID, "valor").send_keys('950')
navegador.find_element(By.ID, "acao").click()
navegador.find_element(By.XPATH, "//*[contains(text(), 'Sacar Dinheiro')]").click()
navegador.find_element(By.ID, "btnConfirmar").click()
navegador.find_element(By.ID, "missao8").click()
print('Jogo 8 Completo!')
