'''
Olá, bem-vindo ao jogo que foi feito para demonstrar na semana académica do IFPB Campus Picuí!
O autor do jogo se chama Daniel Bezerra que é do 1° ano do curso tecnico de informática. Ele também ministrou um minicurso de como fazer um jogo básico em python utilizando o Pygame. Aproveitem o jogo! Obrigado!
'''

import pygame
import random
import sys

# Início do game
pygame.init()

# A janela do jogo
largura_tela = 800
altura_tela = 600
tela = pygame.display.set_mode((largura_tela, altura_tela))  
pygame.display.set_caption("Bem vindo a semana acadêmica no IFPB Campus Picuí")

BRANCO = (255, 255, 255)    
PRETO = (0, 0, 0)
AZUL = (0, 0, 255)
DOURADO = (255, 215, 0)
# Definição das paredes
wall_width = 20
wall_height = 20

# Definição dos jogadores
largura_jogador = 40
altura_jogador = 40

# Direção dos jogadores
x_jogador = 50
y_jogador = 50
velocidade = 5

x_tesouro = 500
y_tesouro = 300

rodando = True

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
        x_jogador -= velocidade
    if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
        x_jogador += velocidade
    if teclas[pygame.K_UP] or teclas[pygame.K_w]:
        y_jogador -= velocidade 
    if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
        y_jogador += velocidade

    tela.fill(BRANCO)    

    pygame.draw.rect(tela, AZUL, (x_jogador, y_jogador, largura_jogador, altura_jogador))
    pygame.draw.circle(tela, DOURADO, (x_tesouro, y_tesouro), 20)
    walls = []    
    wall_x = random.randint(0, largura_tela - wall_width)
    wall_y = random.randint(0, altura_tela - wall_height)
    walls.append((wall_x, wall_y, wall_width, wall_height))
    pygame.draw.rect(tela, PRETO, (wall_x, wall_y, wall_width, wall_height))
    if (teclas[pygame.K_ESCAPE]):
        rodando = False 

    if(x_jogador < x_tesouro + 20 and
        x_jogador + 20 > x_tesouro and  
        y_jogador < y_tesouro + 20 and 
        y_jogador + 20 > y_tesouro):
        print('PARABÉNS, VOCÊ CHEGOU NO TESOURO')
        rodando = False

    pygame.display.flip()    

    pygame.time.Clock().tick(30)    
