import pygame   #Importamos la libreria (o modulo) 

# Iniciamos las funciones de pygame
pygame.init()

ventana_ancho = 800
ventana_alto = 600

screen = pygame.display.set_mode((ventana_ancho,ventana_alto))
pygame.display.set_caption("Mi primer juego")

clock = pygame.time.Clock()
game_status = True            # Para manejar el bucle del juego

#screen.fill((22,153,211))
fondo = pygame.image.load("fondo.jpg")
fondo = fondo.convert()
fondo = pygame.transform.scale(fondo, (ventana_ancho, ventana_alto))
nave = pygame.image.load("nave.png").convert_alpha()
nave = pygame.transform.scale(nave, (100, 130))
pos_x = 350
pos_y = 450
velocidad = 10


nave_ancho = nave.get_width()
nave_alto = nave.get_height()

def mover_nave(teclas,x,y,velocidad):
     
    if teclas [pygame.K_a] or teclas [pygame.K_LEFT]:
        x = x - velocidad  # x -= velocidad
    if teclas [pygame.K_d] or teclas [pygame.K_RIGHT]:
        x = x + velocidad  # x -= velocidad

    return x,y

def limitar_posicion(x,y, ventana_ancho, ventana_alto, objeto_ancho, objeto_alto):
    
    if x < 0:
        x = 0
    if x > ventana_ancho - objeto_ancho: 
        x = ventana_ancho - objeto_ancho    
    if y < 0:
        y = 0
    if y > ventana_alto - objeto_alto: 
        y = ventana_alto - objeto_alto
    return x, y


while game_status:
    eventos = pygame.event.get()  # El get devuelve una lista
    screen.blit(fondo, (0,0))
    screen.blit(nave, (pos_x, pos_y))
    
    #leemos el teclado
    teclas = pygame.key.get_pressed

    #Actualizamos la posicion de la nave 
    pos_x, pos_y = mover_nave(teclas,pos_x,pos_y,velocidad)

    # Limitamos el movimiento
    pos_x, pos_y = limitar_posicion(pos_x, pos_y, ventana_ancho, ventana_alto, nave_ancho, nave_alto)
    #recorremos todos los elementos de la lista
    for evento in eventos:
        if evento.type == pygame.QUIT:
            game_status = False
        print(evento)   # mostramos en la consola los eventos

    screen.blit(fondo, (0,0))
    screen.blit(nave, (pos_x, pos_y))
    pygame.display.update()
    clock.tick(60)
    
pygame.quit()
quit()





