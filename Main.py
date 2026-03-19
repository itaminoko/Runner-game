import pygame
from sys import exit
from random import randint, choice
import math

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        player_walk1 = pygame.image.load('graphics/Player/player_walk_1.png').convert_alpha()
        player_walk2 = pygame.image.load('graphics/Player/player_walk_2.png').convert_alpha()
        self.player_walk = [player_walk1, player_walk2]
        self.player_index = 0
        self.image = self.player_walk[self.player_index]
        self.player_jump = pygame.image.load('graphics/Player/jump.png').convert_alpha()
        self.rect = self.image.get_rect(midbottom = (200, 300))
        self.gravity = 0

        #jump sound
        self.jump_sound = pygame.mixer.Sound('audio/jump.mp3')
        self.jump_sound.set_volume(0.02)

    def handle_jump(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and self.rect.bottom >= 300:
            self.gravity = -20
            self.jump_sound.play()

    def apply_gravity(self):
        self.gravity += 1
        self.rect.y += self.gravity
        if self.rect.bottom >= 300: self.rect.bottom = 300;


    def animate(self):
        if self.rect.bottom < 300:
            self.image = self.player_jump
        else:
            self.player_index += 0.1
            if self.player_index >= len(self.player_walk):
                self.player_index = 0
            self.image = self.player_walk[int(self.player_index)]

    def update(self):
        self.handle_jump()
        self.apply_gravity()
        self.animate()

class Enemy(pygame.sprite.Sprite):
    def __init__(self, type):
        super().__init__()
        if type == 'snail':
            snail_slide1 = pygame.image.load('graphics/snail/snail1.png').convert_alpha()
            snail_slide2 = pygame.image.load('graphics/snail/snail2.png').convert_alpha()
            self.frames = [snail_slide1, snail_slide2]
            y_pos = 300
        else:
            fly_fly1 = pygame.image.load('graphics/Fly/Fly1.png').convert_alpha()
            fly_fly2 = pygame.image.load('graphics/Fly/Fly2.png').convert_alpha()
            self.frames = [fly_fly1, fly_fly2]
            y_pos = 210

        self.image = self.frames[0]
        self.index = 0
        self.rect = self.image.get_rect(midbottom = (randint(900,1100),y_pos))


    def animate(self):
        self.index += 0.1
        if self.index >= len(self.frames): self.index = 0
        self.image = self.frames[int(self.index)]

    def move(self):
        if type == 'snail':
            self.rect.x -= 4
        else:
            self.rect.x -= 6

    def dissapear(self):
        if self.rect.x <= -100: self.kill()
    def update(self):
        self.move()
        self.animate()
        self.dissapear()

#def display_enemies(enemy_list):
   #  if enemy_list:
   #     for enemy_rect in enemy_list:
   #         enemy_rect.x -= 5
   #         if (enemy_rect.bottom == 300):
   #             screen.blit(snail_surf, enemy_rect)
   #         else:
   #             screen.blit(fly_surf, enemy_rect)
   #     enemy_list = [enemy_rect for enemy_rect in enemy_list if enemy_rect.x > -100]
   #     return enemy_list
   # else:
   #       return []

def check_collions():
    if pygame.sprite.spritecollide(player.sprite, enemies, True):
        return False
    else:
        return True

#def player_animation ():
   # global player_surf, player_index
   # if player_rect.bottom < 300:
   #     player_surf = player_jump
   # else:
   #     player_index += 0.1
   #     if player_index >= len(player_walk): player_index = 0
   #     player_surf = player_walk[int(player_index)]

def display_score():
    current_time = int(pygame.time.get_ticks() / 1000) - start_score
    score_surf = test_font.render(f'{current_time}', False, (64, 64, 80))
    score_rect = score_surf.get_rect(center=(400, 50))
    screen.blit(score_surf, score_rect)
    return current_time


pygame.init()
screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption('my_first_game')
clock = pygame.time.Clock()
test_font = pygame.font.Font('font/Pixeltype.ttf', 50)

start_score = 0

# test surfaces
sky_surf = pygame.image.load('graphics/Sky.png').convert_alpha()
ground_surf = pygame.image.load('graphics/ground.png').convert_alpha()

# text
score_surf = test_font.render('My Game', False, 'Green')
score_rect = score_surf.get_rect(center=(400, 50))

#snail
#snail_slide1 = pygame.image.load('graphics/snail/snail1.png').convert_alpha()
#snail_slide2 = pygame.image.load('graphics/snail/snail2.png').convert_alpha()
#snail_slide = [snail_slide1, snail_slide2]
#snail_index = 0
#snail_surf = snail_slide[snail_index]

#fly
#fly_fly1 = pygame.image.load('graphics/Fly/Fly1.png').convert_alpha()
#fly_fly2 = pygame.image.load('graphics/Fly/Fly2.png').convert_alpha()
#fly_fly = [fly_fly1, fly_fly2]
#fly_index = 0
#fly_surf = fly_fly[fly_index]


# player
#player_walk1 = pygame.image.load('graphics/Player/player_walk_1.png').convert_alpha()
#player_walk2 = pygame.image.load('graphics/Player/player_walk_2.png').convert_alpha()
#player_walk = [player_walk1, player_walk2]
#player_index = 0
#player_surf = player_walk[player_index]
#player_jump = pygame.image.load('graphics/Player/jump.png').convert_alpha()

#player_rect = player_surf.get_rect(midbottom=(100, 300))
#player_gravity = 0

# intro image
player_stand = pygame.image.load('graphics/Player/player_stand.png').convert_alpha()
player_stand = pygame.transform.scale2x(player_stand)
player_stand_rect = player_stand.get_rect(center=(400, 200))
# intro text
text1_surf = test_font.render('Runner', False, 'Black')
text1_rect = text1_surf.get_rect(midbottom=(400, 100))

text2_surf = test_font.render('Press SPACE to start', False, 'Black')
text2_surf_rect = text2_surf.get_rect(midtop=(400, 300))

# timer
enemy_timer = pygame.USEREVENT + 1
pygame.time.set_timer(enemy_timer, 1400)

#snail animation timer
#snail_timer = pygame.USEREVENT + 2
#pygame.time.set_timer(snail_timer, 400)

#fly animation timer
#fly_timer = pygame.USEREVENT + 3
#pygame.time.set_timer(fly_timer,100)

# obstacle list
#enemy_list = []


#Groups
player = pygame.sprite.GroupSingle()
player.add(Player())

enemies = pygame.sprite.Group()

game_active = False
bg_music = pygame.mixer.Sound('audio/music.wav')
bg_music.set_volume(0.01)
bg_music.play(loops= -1)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if game_active:
            #if event.type == pygame.KEYDOWN:
                #if event.key == pygame.K_SPACE and player_rect.bottom >= 300:
                   # player_gravity = -21
            if event.type == enemy_timer:
                enemies.add(Enemy(choice(['snail','snail', 'Fly'])))
            #if event.type == snail_timer:
                #if snail_index == 0: snail_index = 1
                #else: snail_index = 0
                #snail_surf = snail_slide[snail_index]
            #if event.type == fly_timer:
                #if fly_index == 0: fly_index = 1
                #else: fly_index = 0
                #fly_surf = fly_fly[fly_index]

        else:
            if event.type == pygame.KEYDOWN:
                game_active = True
                #enemy_list = []
                start_score = int(pygame.time.get_ticks() / 1000)
                #player_rect.midbottom = (100, 300)


    if game_active:
        # draw background
        screen.blit(sky_surf, (0, 0))
        screen.blit(ground_surf, (0, 300))

        # draw score
        pygame.draw.rect(screen, 'Grey', score_rect)
        pygame.draw.rect(screen, 'Grey', score_rect, 10)
        # pygame.draw.line(screen, 'Pink', (0,0), (800, 400), 20)
        score = display_score()

        # snail animation
        #enemy_list = display_enemies(enemy_list)

        # player animation
        #player_gravity += 1
        #player_rect.y += player_gravity
        #if player_rect.bottom >= 300: player_rect.bottom = 300
        #player_animation()
        #screen.blit(player_surf, player_rect)

        #___________________
        #sprite player

        player.draw(screen)
        player.update()
        #sprite enemies
        enemies.draw(screen)
        enemies.update()
        game_active = check_collions()

        # check collisons
        #game_active = check_collions(player_rect, enemy_list)

    else:
        screen.fill('Grey')
        screen.blit(player_stand, player_stand_rect)
        screen.blit(text1_surf, text1_rect)
        screen.blit(text2_surf, text2_surf_rect)




    pygame.display.update()
    clock.tick(60)
