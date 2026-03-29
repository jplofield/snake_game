import pygame
import random
import os

pygame.init()

# Tela
LARGURA, ALTURA = 600, 400
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Snake Neon 🐍")

# Img de fundo
caminho_base = os.path.dirname(__file__)
caminho_imagem = os.path.join(caminho_base, "img (spoiler)", "game_over_screen.jpg")
fundo_img = pygame.image.load(caminho_imagem)
fundo_img = pygame.transform.scale(fundo_img, (LARGURA, ALTURA))

# Overlay
overlay = pygame.Surface((LARGURA, ALTURA))
overlay.set_alpha(120)
overlay.fill((0, 0, 0))

# Cores
COBRA = (0, 255, 180)
COMIDA = (255, 60, 60)
TEXTO = (200, 200, 200)
VERMELHO = (255, 60, 60)

# Config
TAM = 10
VEL = 12

clock = pygame.time.Clock()
fonte = pygame.font.SysFont("consolas", 20)

def desenhar_cobra(lista):
    for bloco in lista:
        pygame.draw.rect(tela, COBRA, [bloco[0], bloco[1], TAM, TAM], border_radius=3)

def mostrar_pontos(pontos):
    texto = fonte.render(f"Score: {pontos}", True, TEXTO)
    tela.blit(texto, [10, 10])

def mensagem(msg, cor):
    linhas = msg.split("\n")
    
    for i, linha in enumerate(linhas):
        texto = fonte.render(linha, True, cor)
        rect = texto.get_rect(center=(LARGURA/2, ALTURA/3 + i * 30))
        tela.blit(texto, rect)

def jogo():
    x, y = LARGURA // 2, ALTURA // 2
    dx, dy = 0, 0

    cobra = []
    comprimento = 1

    comida_x = round(random.randrange(0, LARGURA - TAM) / 10) * 10
    comida_y = round(random.randrange(0, ALTURA - TAM) / 10) * 10

    rodando = True
    perdeu = False

    while rodando:

        while perdeu:
            tela.blit(fundo_img, (0, 0))   
            tela.blit(overlay, (0, 0)) 

            mensagem("Sobrou nada!\nR = Tentar de novo | Espaço = SUCUMBA!", VERMELHO)
            pygame.display.update()

            for evento in pygame.event.get():
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_SPACE:
                        rodando = False
                        perdeu = False
                    if evento.key == pygame.K_r:
                        jogo()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT and dx == 0:
                    dx, dy = -TAM, 0
                elif evento.key == pygame.K_RIGHT and dx == 0:
                    dx, dy = TAM, 0
                elif evento.key == pygame.K_UP and dy == 0:
                    dx, dy = 0, -TAM
                elif evento.key == pygame.K_DOWN and dy == 0:
                    dx, dy = 0, TAM

        x += dx
        y += dy

        if x < 0 or x >= LARGURA or y < 0 or y >= ALTURA:
            perdeu = True

        # Fundo
        tela.fill((15, 15, 15))  # fundo simples durante o jogo

        pygame.draw.rect(tela, COMIDA, [comida_x, comida_y, TAM, TAM], border_radius=3)

        cabeca = [x, y]
        cobra.append(cabeca)

        if len(cobra) > comprimento:
            del cobra[0]

        for parte in cobra[:-1]:
            if parte == cabeca:
                perdeu = True

        desenhar_cobra(cobra)

        if x == comida_x and y == comida_y:
            comida_x = round(random.randrange(0, LARGURA - TAM) / 10) * 10
            comida_y = round(random.randrange(0, ALTURA - TAM) / 10) * 10
            comprimento += 1

        mostrar_pontos(comprimento - 1)

        pygame.display.update()
        clock.tick(VEL)

    pygame.quit()
    quit()

jogo()