import random

dados = [1,2,3,4,5]
score_names = ['Aces','Twos','Threes','Fours','Fives','Sixes','ThreeOf','FourOf','FullH','Lg St','Sm St','Yahtzee','Chance']
scores = ['','','','','','','','','','','','','']

def roll_dice(numeros_dados:str):
    for i in numeros_dados:
        indice = int(i) - 1
        dados[indice] = random.randint(1,6)

def display_dice():
    print('____________________')
    for i in range(len(dados)):
        print(f'{i+1}. {dados[i]}')
    print('____________________')

def display_score_table():
    print('____________________')
    for i in range(len(scores)):
        print(f'{i+1}.{score_names[i]}\t{scores[i]}')
    print('____________________')

def should_reroll():
    response = input("Queres volver a tirar los dados? (s/n)")
    if response == 's' or response == 'S':
        return True
    else:
        return False

def enter_scores():
    categoria = int(input("Donde queres guardar los puntos? (Ingresa un numero de categoria)"))
    if scores[categoria-1] == '':
        if 1 <= categoria <= 6:
            fill_in_numerical(categoria)
        elif categoria == 7:
            fill_in_three_or_four_of_a_kind(categoria,3)
        elif categoria == 8:
            fill_in_three_or_four_of_a_kind(categoria,4)
        elif categoria == 9:
            fill_in_full_house(categoria)
        elif categoria == 10:
            fill_in_lg_straight(categoria)
        elif categoria == 11:
            fill_in_sm_straight(categoria)
        elif categoria == 12:
            fill_in_yahtzee(categoria)
        elif categoria == 13:
            fill_in_chance(categoria)
    else:
        print('Elegiste una categoria la cual ya tiene puntos guardados')
        enter_scores()
    
def fill_in_chance(categoria):
    scores[categoria-1] = sum(dados)

def fill_in_numerical(numero):
    puntos = 0
    for dado in dados:
        if dado == numero:
            puntos += dado
    scores[numero-1] = puntos

def fill_in_three_or_four_of_a_kind(categoria,count):
    lista_de_ocurrencias = [0,0,0,0,0,0]
    for dado in dados:
        lista_de_ocurrencias[dado-1] += 1
    if count in lista_de_ocurrencias:
        scores[categoria-1] = sum(dados)
    else:
        scores[categoria-1] = 0

def fill_in_yahtzee(categoria):
    lista_de_ocurrencias = [0,0,0,0,0,0]
    for dado in dados:
        lista_de_ocurrencias[dado-1] += 1
    if 5 in lista_de_ocurrencias:
        scores[categoria-1] = 50
    else:
        scores[categoria-1] = 0

def fill_in_full_house(categoria):
    lista_de_ocurrencias = [0,0,0,0,0,0]
    for dado in dados:
        lista_de_ocurrencias[dado-1] += 1
    if 3 in lista_de_ocurrencias and 2 in lista_de_ocurrencias:
        scores[categoria-1] = 25
    else:
        scores[categoria-1] = 0

def fill_in_lg_straight(categoria):
    dados.sort()
    largo_consecutivo = 0
    for i in range(1,5):
        if dados[i-1] == dados[i] - 1:
            largo_consecutivo += 1
        else:
            largo_consecutivo = 0
    if largo_consecutivo == 4:
        scores[categoria-1] = 40
    else:
        scores[categoria-1] = 0

def fill_in_sm_straight(categoria):
    dados_no_duplicados = list(set(dados))
    dados_no_duplicados.sort()
    largo_consecutivo = 0
    for i in range(1,len(dados_no_duplicados)):
        if dados_no_duplicados[i-1] == dados_no_duplicados[i] - 1:
            largo_consecutivo += 1
            if largo_consecutivo == 3:
                scores[categoria-1] = 30
                return
        else:
            largo_consecutivo = 0
    scores[categoria-1] = 0

for turno in range(len(scores)):
    roll_dice("12345")
    display_score_table()
    display_dice()

    for i in range(2):
        reroll = should_reroll()
        if reroll:
            dice_to_reroll = input("Ingresa los numeros de dado que quieras hacer reroll (sin espacios): ")
            roll_dice(dice_to_reroll)
            display_dice()
        else:
            break
    display_score_table()
    display_dice()
    enter_scores()
    display_score_table()

print(f"Tu puntaje es: {sum(scores)}")
