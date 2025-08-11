from typing import Any

import pygame

from pygame.locals import *

from sys import exit

pygame.init ()

# configurações básicas

pygame.display.set_caption('Hora de Anventura')

largura, altura = 1280, 600

tela = pygame.display.set_mode ( ( largura, altura ) )

fps = pygame.time.Clock()

chão = pygame.image.load ( 'imagens_sprites/chao_01.png' ). convert ()

chão = pygame.transform.scale ( chão, ( 400 * 2, 32 * 2 ) )

ceu = pygame.image.load ( 'imagens_sprites/ceu_01.png '). convert ()

ceu = pygame.transform.scale ( ceu, ( 96 * 14, 40 * 14 ) )

pos_ceu = ( 0, -10 )

pos_chao = ( 0, 550 )

pos_chao_finalizar = ( 482, 550 )

fonte = pygame.font.Font ( 'Fonte/Pixeltype.ttf', 50)

musica_alegremente_melancolica_e_relaxante = pygame.mixer.music.load('Audio/Come along with me.mp3')
pygame.mixer.music.play(-1)

# finn, o humano

finn = pygame.image.load ( 'imagens_sprites/finn_o_heroi.png' ). convert_alpha ()

finn_passo_1 = pygame.image.load ( 'imagens_sprites/finn_anda_01.png' ). convert_alpha ()

finn_passo_2 = pygame.image.load ( 'imagens_sprites/finn_anda_02.png' ). convert_alpha ()

finn_andando = [ finn_passo_1, finn_passo_2 ]

finn_parado = [ finn, finn ]

indice_finn = 0


finn = pygame.transform.scale ( finn, (9 * 5, 16 * 5 ) )

rect_finn = finn.get_rect ( midbottom = ( 150, 550 ) )

finn_atack1 = pygame.image.load ( 'imagens_sprites/finn_golpes1.png' ). convert_alpha ()

finn_atack2 = pygame.image.load ( 'imagens_sprites/finn_golpes2.png' ). convert_alpha ()

finn_atack3 = pygame.image.load ( 'imagens_sprites/finn_golpes3.png' ). convert_alpha ()

finn_atack4 = pygame.image.load ( 'imagens_sprites/finn_golpes4.png' ). convert_alpha ()

finn_ataques_no_geral = [ finn_atack1, finn_atack2, finn_atack3,  finn_atack4 ]

indice_attack = 0

finn_atack1_L = pygame.image.load ( 'imagens_sprites/finn_golpes1_L.png' ). convert_alpha ()

finn_atack2_L = pygame.image.load ( 'imagens_sprites/finn_golpes2_L.png' ). convert_alpha ()

finn_atack3_L = pygame.image.load ( 'imagens_sprites/finn_golpes3_L.png' ). convert_alpha ()

finn_atack4_L = pygame.image.load ( 'imagens_sprites/finn_golpes4_L.png' ). convert_alpha ()

finn_ataques_no_geral_L = [ finn_atack1_L, finn_atack2_L, finn_atack3_L,  finn_atack4_L ]


gravidade = 0

vida = 35


game_rodando = True



def finn_animação_andando():

    global finn, indice_finn

    indice_finn += 0.1

    if indice_finn > len ( finn_andando ):

        indice_finn = 0

    finn = finn_andando [ int ( indice_finn ) ]

    finn = pygame.transform.scale ( finn, (9 * 5, 16 * 5 ) )


def attack():

    global finn, indice_attack

    indice_attack += 0.1

    if indice_attack >= len ( finn_ataques_no_geral ):

        indice_attack = 0

    finn = finn_ataques_no_geral [ int ( indice_attack ) ]

    finn = pygame.transform.scale ( finn, (20 * 5, 17 * 5 ) )

def attack_right():

    global finn, indice_attack

    indice_attack += 0.1

    if indice_attack >= len ( finn_ataques_no_geral ):

        indice_attack = 0

    finn = finn_ataques_no_geral [ int ( indice_attack ) ]

    finn = pygame.transform.scale ( finn, (20 * 5, 17 * 5 ) )


def attack_left():

    global finn, indice_attack

    indice_attack += 0.1

    if indice_attack >= len ( finn_ataques_no_geral_L ):

        indice_attack = 0

    finn = finn_ataques_no_geral_L [ int ( indice_attack ) ]

    finn = pygame.transform.scale ( finn, (20 * 5, 17 * 5 ) )


'''
# deu errado, classe é muito eh paia :/
#  class heroi:
#     def __init__ (self):
#         self.vida = 20
#         self.dano = 5

# finn = heroi()

'''

# viloess ( risadas maleficas )

# limão_grab

limao_grab1 = pygame.image.load ( 'imagens_sprites/limao_grab1.png' ). convert_alpha()
# limao_grab2 = pygame.image.load ( 'imagens_sprites/limao_grab2.png' ). convert_alpha()
# limao_grab3 = pygame.image.load ( 'imagens_sprites/limao_grab3.png' ). convert_alpha()
# limao_grab4 = pygame.image.load ( 'imagens_sprites/limao_grab4.png' ). convert_alpha()
# limao_grab5 = pygame.image.load ( 'imagens_sprites/limao_grab5.png' ). convert_alpha()

limao_grab1 = pygame.transform.scale ( limao_grab1, (9 * 5, 16 * 5 ) )

rect_limão_grab = limao_grab1.get_rect( bottomleft = ( 700, 550 ) )

guarda_banana_zumbi = pygame.image.load( 'imagens_sprites/Guarda_banana_zumbi.png' )

guarda_banana_zumbi = pygame.transform.scale (guarda_banana_zumbi, (16 * 5, 16 * 5) )

rect_banana_zumbi = guarda_banana_zumbi.get_rect( midbottom = ( 10, 550) )





# indice_grab = 0

# grab_apanhando = [ limao_grab1, limao_grab2 ]

# grab_andando = [ limao_grab3, limao_grab4, limao_grab5 ]

'''

def limão_grab_andando():

    global limao_grab1, indice_grab

    indice_grab += 0.1

    if indice_grab > len ( int ( grab_andando ) ):

        indice_grab = 0

    limao_grab1 = grab_andando [ int ( indice_grab ) ]

    limao_grab1 = pygame.transform.scale ( limao_grab1, ( 9 * 5, 16 * 5 ) )

'''
# lendaria >>>>>>

A_Espada_de_Grama_GOAT = pygame.image.load( 'imagens_sprites/A_lendaria_Espada_de_Grama.png' ). convert_alpha ()

A_lendaria_Espada = pygame.transform.scale (A_Espada_de_Grama_GOAT, ( 16 * 5, 16 * 5 ) )

rect_Espada_Grama = A_lendaria_Espada.get_rect(center = (80,77))

fundo_da_Espada = pygame.Surface( ( 16 * 6, 16 * 5) )

fundo_da_Espada.fill('Mintcream')

tela_de_fundo = pygame.image.load ('imagens_sprites/bmo_r2.jpg')



dano1 = 0

dano2 = 0

inimigos_de_f = 0

texto_inimigos = fonte.render (f'{inimigos_de_f}', True, 'Crimson')

texto_de_espera = fonte.render('O BMO se divertiu de assisti-lo jogar!!', False, (0,0,0))
texto_de_espera_2 = fonte.render ('Pressione a tecla SPACE para entrar nessa Aventura novamente!!!', False, (0,0,0))




while True:

    for event in pygame.event.get():

        if event.type == QUIT:

            pygame.quit()
    
            exit()

        if game_rodando:

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_UP and rect_finn.bottom == 550:
                
                 gravidade = -25
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_rodando = True
                dano = 0
                vida = 35
                rect_limão_grab.x = 1450
                rect_banana_zumbi.x = 1450
                inimigos_de_f = 0



    if game_rodando:

        mensagem = f'{inimigos_de_f}'

        texto = fonte.render (mensagem, False, 'Firebrick1')

        recuperar_vida = False

        recuperar_vida2 = False
        

        key = pygame.key.get_pressed()

        if key [ K_RIGHT ]:

            finn_animação_andando ()

            rect_finn.x += 3
        

        if key [ K_a ]:
            attack()

        if key [ K_a ] and  [ K_RIGHT]:

            attack_right()

            if rect_limão_grab.colliderect(rect_finn):
                rect_limão_grab.x += 60
                dano1 += 2
                inimigos_de_f += 2
            if dano1 > 1:
                rect_limão_grab.x = 1450
                recuperar_vida = not recuperar_vida

            if rect_banana_zumbi.colliderect(rect_finn):
                rect_banana_zumbi.x -= 60
                dano2 += 2
                inimigos_de_f += 1
            if dano2 > 1:
                rect_banana_zumbi.x = 1450
                recuperar_vida2 = not recuperar_vida2

        if key [ K_LEFT ]:

            finn_animação_andando ()

            rect_finn.x -= 3
        
        if key [ K_LEFT ] and key [K_a]:

            attack_left()

            if rect_limão_grab.colliderect(rect_finn):
                rect_limão_grab.x += 60
                dano1 += 1
                inimigos_de_f += 2
            if dano1 > 2:
                rect_limão_grab.x = 1450
                recuperar_vida = not recuperar_vida

            if rect_banana_zumbi.colliderect(rect_finn):
                rect_banana_zumbi.x -= 60
                dano2 += 1
                inimigos_de_f += 1
            if dano2 > 4:
                rect_banana_zumbi.x = 1450
                recuperar_vida2 = not recuperar_vida2



        if rect_finn.colliderect(rect_limão_grab):
            rect_finn.x -= 60
            inimigos_de_f -= 1
            vida -= 1
        if rect_finn.colliderect(rect_banana_zumbi):
            rect_finn.x += 60
            inimigos_de_f -= 1
            vida -= 1


        tela.blit ( ceu, ( pos_ceu ) )

        tela.blit ( chão, ( pos_chao ) )

        tela.blit ( chão, ( pos_chao_finalizar ) )

        tela.blit ( limao_grab1, rect_limão_grab )

        tela.blit ( finn, rect_finn )

        tela.blit (fundo_da_Espada, rect_Espada_Grama)

        tela.blit ( A_lendaria_Espada, rect_Espada_Grama )

        tela.blit( guarda_banana_zumbi, rect_banana_zumbi )


        tela.blit (texto, (94,84))

        # tela.blit ( mensagem_01, ( 23, 40 ) )


        gravidade += 1

        rect_finn.y += gravidade

        if rect_finn.bottom >= 550:

            rect_finn.bottom = 550

        rect_limão_grab.x -= 2

        rect_banana_zumbi.x += 2

        if recuperar_vida:
            dano1 = 0
        
        if rect_limão_grab.x < -10:
            rect_limão_grab.x = 1450

        rect_banana_zumbi.x += 1

        if recuperar_vida2:
            dano2 = 0
        
        if rect_banana_zumbi.x > 1400:
            rect_banana_zumbi.x = -120
        if vida < 0:
            game_rodando = not game_rodando

    else:
        fundo = pygame.Surface((1280, 600))
        fundo.fill ('Mintcream')
        tela.blit(fundo, (0,0))
        tela.blit(tela_de_fundo, (450, 130))
        tela.blit (texto_de_espera, (70,40))
        tela.blit (texto_de_espera_2, (70,90))
        









    pygame.display.update ()

    fps.tick( 60 )



    