import pygame
import random
import os

# Configurações iniciais
WIDTH = 480
HEIGHT = 600
FPS = 60

# Cores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Inicialização do Pygame
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")
clock = pygame.time.Clock()

# Carregar assets
game_folder = os.path.dirname(__file__)
img_folder = os.path.join(game_folder, 'img')
snd_folder = os.path.join(game_folder, 'snd')

# Carregar imagens (você precisa baixar esses arquivos)
player_img = pygame.image.load(os.path.join(img_folder, 'player.webp')).convert()
enemy_img = pygame.image.load(os.path.join(img_folder, 'enemy.webp')).convert()
bullet_img = pygame.image.load(os.path.join(img_folder, 'laser.webp')).convert()
background = pygame.image.load(os.path.join(img_folder, 'starfield.webp')).convert()

# Carregar sons (você precisa baixar esses arquivos)
shoot_sound = pygame.mixer.Sound(os.path.join(snd_folder, 'pew.ogg'))
explosion_sounds = [
    pygame.mixer.Sound(os.path.join(snd_folder, 'expl3.ogg')),
    pygame.mixer.Sound(os.path.join(snd_folder, 'expl6.ogg'))
]

class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.transform.scale(player_img, (50, 38))
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 10
        self.speedx = 0

    def update(self):
        self.speedx = 0
        keystate = pygame.key.get_pressed()
        if keystate[pygame.K_LEFT]:
            self.speedx = -5
        if keystate[pygame.K_RIGHT]:
            self.speedx = 5
        self.rect.x += self.speedx
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH
        if self.rect.left < 0:
            self.rect.left = 0

    def shoot(self):
        bullet = Bullet(self.rect.centerx, self.rect.top)
        all_sprites.add(bullet)
        bullets.add(bullet)
        shoot_sound.play()

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.transform.scale(enemy_img, (50, 38))
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(WIDTH - self.rect.width)
        self.rect.y = random.randrange(-100, -40)
        self.speedy = random.randrange(1, 4)

    def update(self):
        self.rect.y += self.speedy
        if self.rect.top > HEIGHT + 10:
            self.rect.x = random.randrange(WIDTH - self.rect.width)
            self.rect.y = random.randrange(-100, -40)
            self.speedy = random.randrange(1, 4)

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = bullet_img
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speedy = -10

    def update(self):
        self.rect.y += self.speedy
        if self.rect.bottom < 0:
            self.kill()

all_sprites = pygame.sprite.Group()
enemies = pygame.sprite.Group()
bullets = pygame.sprite.Group()

player = Player()
all_sprites.add(player)

for i in range(8):
    e = Enemy()
    all_sprites.add(e)
    enemies.add(e)

score = 0
font = pygame.font.Font(None, 36) # Cria a fonte uma vez fora do loop

# Game loop
running = True
while running:
    clock.tick(FPS)
    
    # Processar eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.shoot()

    # Atualizar
    all_sprites.update()

    # Verificar colisões entre projéteis e inimigos
    hits = pygame.sprite.groupcollide(enemies, bullets, True, True)
    for hit in hits:
        score += 10
        random.choice(explosion_sounds).play()
        e = Enemy()
        all_sprites.add(e)
        enemies.add(e)

    # Verificar colisão entre jogador e inimigos
    hits = pygame.sprite.spritecollide(player, enemies, False)
    if hits:
        running = False

    # Desenhar
    screen.blit(background, (0, 0))
    all_sprites.draw(screen)
    
    # Desenhar score
    text = font.render(f"Score: {score}", True, WHITE) # Renderiza o texto a cada frame
    screen.blit(text, (10, 10))
    
    pygame.display.flip()

pygame.quit()