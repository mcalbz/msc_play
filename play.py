import pygame

pygame.init()
LARGURA, ALTURA = 400, 250
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Meu Player de Música")
try:
    pygame.mixer.music.load('musica.mp3')
    pygame.mixer.music.play(-1)  # Reproduzir a música em loop
except:
    print("Erro: Arquivo de música não encontrado.")

volume = 0.5
pygame.mixer.music.set_volume(volume)
tocando = True

try:
    fundo = pygame.image.load('imagem.jpg')
    fundo = pygame.transform.smoothscale(fundo, (LARGURA, ALTURA))
except:
    fundo = pygame.Surface((LARGURA, ALTURA))
    fundo.fill((50, 50, 50)) 

fonte = pygame.font.SysFont('arial', 20, bold=True)

while tocando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            tocando = False
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_UP:
                volume = min(1.0, volume + 0.05)
                pygame.mixer.music.set_volume(volume)
            elif evento.key == pygame.K_DOWN:
                volume = max(0.0, volume - 0.05)
                pygame.mixer.music.set_volume(volume)
            elif evento.key == pygame.K_p:
                pygame.mixer.music.pause()
            elif evento.key == pygame.K_r:
                pygame.mixer.music.unpause()
            elif evento.key == pygame.K_s:
                pygame.mixer.music.stop()
                tocando = False

    tela.blit(fundo, (0, 0))

    pygame.draw.rect(tela, (0, 0, 0), (50, 180, 300, 20)) 
    pygame.draw.rect(tela, (255, 255, 255), (50, 180, 300 * volume, 20))
    volume_texto = f"Volume: {int(volume * 100)}%"
    texto_volume = fonte.render(volume_texto, True, (255, 255, 255))
    tela.blit(texto_volume, (LARGURA // 2 - texto_volume.get_width() // 2, 140))
    nome_musica = " Avenged Sevenfold"
    texto_musica = fonte.render(nome_musica, True, (255, 255, 255))
    tela.blit(texto_musica, (LARGURA // 2 - texto_musica.get_width() // 2, 50))
    pygame.display.flip()

pygame.quit()