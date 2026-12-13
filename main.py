import pygame
import random
import asyncio
import sys

pygame.mixer.pre_init(44100, -16, 2, 4096)
pygame.init()
if pygame.joystick.get_count() >= 1:
  joystick = pygame.joystick.Joystick(0)
  joystick.init()

speed = 50
velocity = 200
start = False
backround_x = 0
x = 50
y = 100
gravity = 150
obs_start = 3
timer_e = 0
timer_m = 0
timer_h = 0
difficulty = 'easy'
difficulty_timer = 0
game_over = False
score = 0
high_score = 0

jump = False
jumptime = 0
number = 1
obsticles = {}
interval_m = random.randint(1, 5)
interval_e = random.randint(3, 5)
interval_h = random.randint(2, 6)
again_on = False
again_timer = 0
select1 = True
select2 = False
select3 = False
select4 = True
select = False
game_over_sound_played = False


font = pygame.font.Font(None, 50)
font3 = pygame.font.Font(None, 15)
font4 = pygame.font.Font(None, 80)
text = font.render('Press enter to start', False, (250, 250, 250))

text2 = font4.render('Game Over', False, (250, 0, 0))

font2 = pygame.font.Font(None, 25)
text3 = font2.render('Press enter to start', False, (250, 250, 250))

screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption('Cursed Flappy bird')
clock = pygame.time.Clock()

#music
pygame.mixer.music.load('assets/music/backround_music.ogg')
pygame.mixer.music.set_volume(0.3)

game_over_music = pygame.mixer.Sound('assets/music/game_over_sound.ogg')
jump_music = pygame.mixer.Sound('assets/music/jump.ogg')
selecting_sound = pygame.mixer.Sound('assets/music/selecting.ogg')
select_sound = pygame.mixer.Sound('assets/music/selected.ogg')

def play_music(file):
    pygame.mixer.music.stop()
    pygame.mixer.music.load(file)
    pygame.mixer.music.play(-1)

#backround
image = pygame.image.load('assets/backround.png').convert_alpha()
image = pygame.transform.smoothscale(image, (800, 400))
light_overlay = pygame.Surface((800, 400))
light_overlay.fill((35, 35, 35))


#UI files

#heading
heading = pygame.image.load('assets/heading.png').convert_alpha()
heading = pygame.transform.smoothscale(heading, (400, 220))

#menu
menu1 = pygame.image.load('assets/menu1.png').convert_alpha()
menu2 = pygame.image.load('assets/menu2.png').convert_alpha()
menu1 = pygame.transform.smoothscale(menu1, (300, 300))
menu2 = pygame.transform.smoothscale(menu2, (300, 300))

#pause button
pause_button = pygame.image.load('assets/pause_button.png').convert_alpha()
pause_button = pygame.transform.smoothscale(pause_button, (50, 40))
font1 = pygame.font.Font(None, 20)

#gameover

game_over_image = pygame.image.load('assets/game_over.png')
game_over_image = pygame.transform.smoothscale(game_over_image, (400, 360))

#buttons files
to_menu_button = pygame.image.load('assets/to_menu_button.png').convert_alpha()
to_menu_button = pygame.transform.smoothscale(to_menu_button, (200, 200))
to_menu_button_selected = pygame.image.load('assets/to_menu_button_selected.png').convert_alpha()
to_menu_button_selected = pygame.transform.smoothscale(to_menu_button_selected, (200, 200))

retry_button = pygame.image.load('assets/retry_button.png').convert_alpha()
retry_button = pygame.transform.smoothscale(retry_button, (200, 200))
retry_button_selected = pygame.image.load('assets/retry_button_selected.png').convert_alpha()
retry_button_selected = pygame.transform.smoothscale(retry_button_selected, (200, 200))

#bird files
#image
bird = pygame.image.load('assets/bird.png').convert_alpha()
bird_up = pygame.image.load('assets/bird_up.png').convert_alpha()
bird_down = pygame.image.load('assets/bird_down.png').convert_alpha()
bird_down = pygame.transform.smoothscale(bird_down, (50, 50))
bird_up = pygame.transform.smoothscale(bird_up, (50, 50))
bird = pygame.transform.smoothscale(bird, (50, 50))

#mask
bird_mask = pygame.mask.from_surface(bird)
bird_up_mask = pygame.mask.from_surface(bird_up)
bird_down_mask = pygame.mask.from_surface(bird_down)

#obsticles files

#EASY

#tree
obs_tree = pygame.image.load('assets/obs_tree.png').convert_alpha()
obs_tree = pygame.transform.smoothscale(obs_tree, (250, 250))

#spider
obs_spider = pygame.image.load('assets/obs_spider.png').convert_alpha()
obs_spider = pygame.transform.smoothscale(obs_spider, (160, 180))

#MEDIUM

#bat
obs_bat1 = pygame.image.load('assets/obs_bat1.png').convert_alpha()
obs_bat2 = pygame.image.load('assets/obs_bat2.png').convert_alpha()
obs_bat3 = pygame.image.load('assets/obs_bat3.png').convert_alpha()
obs_bat1 = pygame.transform.smoothscale(obs_bat1, (50, 50))
obs_bat2 = pygame.transform.smoothscale(obs_bat2, (50, 50))
obs_bat3 = pygame.transform.smoothscale(obs_bat3, (50, 50))

#bird
obs_bird1 = pygame.image.load('assets/obs_bird1.png').convert_alpha()
obs_bird2 = pygame.image.load('assets/obs_bird2.png').convert_alpha()
obs_bird3 = pygame.image.load('assets/obs_bird3.png').convert_alpha()
obs_bird1 = pygame.transform.smoothscale(obs_bird1, (50, 50))
obs_bird2 = pygame.transform.smoothscale(obs_bird2, (50, 50))
obs_bird3 = pygame.transform.smoothscale(obs_bird3, (50, 50))

#HARD

#ghost
obs_ghost = pygame.image.load('assets/obs_ghost.png').convert_alpha()
obs_ghost = pygame.transform.smoothscale(obs_ghost, (80, 80))
target_1 = pygame.image.load('assets/target.png').convert_alpha()
target_1 = pygame.transform.smoothscale(target_1, (30, 30))

#skull
obs_skull = pygame.image.load('assets/obs_skull.png').convert_alpha()
obs_skull = pygame.transform.smoothscale(obs_skull, (50, 50))

#skeleton
obs_skeleton1 = pygame.image.load('assets/obs_skeleton1.png').convert_alpha()
obs_skeleton2 = pygame.image.load('assets/obs_skeleton2.png').convert_alpha()
obs_skeleton3 = pygame.image.load('assets/obs_skeleton3.png').convert_alpha()
obs_skeleton1 = pygame.transform.smoothscale(obs_skeleton1, (150, 150))
obs_skeleton2 = pygame.transform.smoothscale(obs_skeleton2, (150, 150))
obs_skeleton3 = pygame.transform.smoothscale(obs_skeleton3, (150, 150))




#masks
tree_mask = pygame.mask.from_surface(obs_tree)
spider_mask = pygame.mask.from_surface(obs_spider)
ghost_mask = pygame.mask.from_surface(obs_ghost)
skull_mask = pygame.mask.from_surface(obs_skull)

skeleton_masks = [
  pygame.mask.from_surface(obs_skeleton1),
  pygame.mask.from_surface(obs_skeleton2),
  pygame.mask.from_surface(obs_skeleton3)
]

bat_masks = [
  pygame.mask.from_surface(obs_bat1),
  pygame.mask.from_surface(obs_bat2),
  pygame.mask.from_surface(obs_bat3)
]

bird_masks = [
  pygame.mask.from_surface(obs_bird1),
  pygame.mask.from_surface(obs_bird2),
  pygame.mask.from_surface(obs_bird3)
]

#obsticles types 
obsticles_types_easy = ['obs_tree', 'obs_spider']
obsticles_types_medium = ['obs_bat', 'obs_bird']
obsticles_types_hard = ['obs_ghost', 'obs_skull', 'obs_skeleton']

def render_backround(image, speed, dt, backround_x):
  backround_x -= speed * dt
  screen.blit(image, (backround_x, 0))
  screen.blit(image, (backround_x + 800, 0))

  if backround_x + 800 <= 0:
    backround_x = 0
    
  
  return backround_x

def render_flappy(dt, x, y, gravity, jump, jumptime):
  y += gravity * dt
  if jump < 1:
    state = bird_down
    player_mask = bird_down_mask
  if jump >= 1:
    state = bird_up
    player_mask = bird_up_mask
    y -= 300 * dt
    jumptime += dt
    if jumptime >= 0.4 and jump == 1:
      state = bird
      player_mask = bird_mask
      y += 150 * dt
    if jumptime >= 0.5:
      jump -= 1
      jumptime = 0
  
  screen.blit(state, (x, y))

  return y, jump, jumptime, player_mask

def obsticles_easy(timer_e, number, obsticles, dt, interval_e, difficulty_timer):
  timer_e += dt
  if timer_e >= interval_e:
    type = random.choice(obsticles_types_easy)
    if type == 'obs_spider':
      y = 0
    else:
      y = 120
      
    obsticles[number] = {
    'x': 850,
    'y': y,
    'type': type,
    }
    number += 1
    timer_e = 0
    interval_e = random.randint(5, 10)
  return obsticles, number, timer_e, interval_e
  

def obsticles_medium(timer_m, number, obsticles, dt, interval_m, difficulty_timer):
  timer_m += dt
  if timer_m >= interval_m:
    random_y = random.randint(5, 270)
    type = random.choice(obsticles_types_medium)
    if type == 'obs_bat':
      obsticles[number] = {
      'x': 850,
      'y': random_y,
      'type': type,
      'timer': 0,
      'up': random_y + 100,
      'down': random_y - 100,
      'done': False
    }
    else:
      obsticles[number] = {
        'x': 850,
        'y': random_y,
        'type': type,
        'timer': 0
      }
    number += 1
    timer_m = 0
    if difficulty_timer < 50:
      interval_m = random.randint(1, 5)
    elif difficulty_timer >= 50 and difficulty_timer < 100:
      interval_m = random.randint(1, 3)
    elif difficulty_timer >= 100:
      interval_m = random.randint(1, 1)
  return obsticles, number, timer_m, interval_m

def obsticles_hard(timer_h, number, obsticles, dt, interval_h, difficulty_timer):
  timer_h += dt
  if timer_h >= interval_h:
    random_y = random.randint(5, 270)
    type = random.choice(obsticles_types_hard)

    if type == 'obs_ghost':
      obsticles[number] = {
      'x': 850,
      'y': random_y,
      'type': type,
      'timer': 0,
      'chosen': False,
      'target_x': None,
      'target_y': None,
      'distance_x': None,
      'distance_y': None
      }
    elif type == 'obs_skeleton':
      obsticles[number] = {
      'x': 850,
      'y': 200,
      'type': type,
      'timer': 0
      }
    elif type == 'obs_skull':
      obsticles[number] = {
      'x': 850,
      'y': random_y,
      'type': type,
      'timer': 0
      }
      
    number += 1
    timer_h = 0
    if difficulty_timer < 100:
      interval_h = random.randint(2, 6)
    else:
      interval_h = random.randint(2, 4)
  return obsticles, number, timer_h, interval_h
    

def render_obs(obsticles, dt, speed, player_mask, x, y, game_over):
  to_delete = []
  for id, obsticle in obsticles.items():
    if obsticle['type'] == 'obs_tree' or obsticle['type'] == 'obs_spider':
      obsticle['x'] -= speed * dt
      if obsticle['type'] == 'obs_tree':
        enemy_mask = tree_mask
        state = obs_tree
      elif obsticle['type'] == 'obs_spider':
        enemy_mask = spider_mask
        state = obs_spider
    
    if obsticle['type'] == 'obs_bird':
      obsticle['timer'] += dt
      if obsticle['timer'] < 0.125:
        enemy_mask = bird_masks[0]
        state = obs_bird1
      elif obsticle['timer'] < 0.25:
        enemy_mask = bird_masks[1]
        state = obs_bird2
      elif obsticle['timer'] < 0.5:
        enemy_mask = bird_masks[2]
        state = obs_bird3
      else:
        obsticle['timer'] = 0
        enemy_mask = bird_masks[0]
        state = obs_bird1
      obsticle['x'] -= (speed + 50) * dt

    if obsticle['type'] == 'obs_bat':
      obsticle['timer'] += dt
      if obsticle['timer'] < 0.5:
        enemy_mask = bat_masks[0]
        state = obs_bat1
      elif obsticle['timer'] < 1:
        enemy_mask = bat_masks[1]
        state = obs_bat2
      elif obsticle['timer'] < 1.5:
        enemy_mask = bat_masks[2]
        state = obs_bat3
      else:
        obsticle['timer'] = 0
        enemy_mask = bat_masks[0]
        state = obs_bat1
      obsticle['x'] -= (speed + 50) * dt
      
      if obsticle['done'] == False:
        obsticle['y'] += (speed + 50) * dt
        if obsticle['y'] > obsticle['up']:
          obsticle['done'] = True
      elif obsticle['done'] == True:
        obsticle['y'] -= (speed + 50) * dt
        if obsticle['y'] < obsticle['down']:
          obsticle['done'] = False

    if obsticle['type'] == 'obs_ghost':
      obsticle['timer'] += dt
      state = obs_ghost
      enemy_mask = ghost_mask
      obsticle['x'] -= (speed + 25) * dt
      if obsticle['x'] > x and obsticle['timer'] > 3 and obsticle['chosen'] == False:
        obsticle['target_x'] = x - 10
        obsticle['target_y'] = y - 10
        obsticle['distance_x'] = obsticle['x'] - obsticle['target_x']
        obsticle['distance_y'] = obsticle['target_y'] - obsticle['y']
        obsticle['chosen'] = True
      elif obsticle['x'] > x and obsticle['timer'] > 3 and obsticle['timer'] < 5:
        screen.blit(target_1, (obsticle['target_x'], obsticle['target_y']))
      elif obsticle['x'] > x and obsticle['timer'] > 5 and obsticle['chosen'] == True:
        if obsticle['x'] != obsticle['target_x']:
          obsticle['x'] -= obsticle['distance_x'] * dt
        if obsticle['y'] != obsticle['target_y']:
          obsticle['y'] += obsticle['distance_y'] * dt
      elif obsticle['timer'] > 6 and abs(obsticle['x'] - obsticle['target_x']) < 2 and abs(obsticle['y'] - obsticle['target_y']) < 2:
        obsticle['chosen'] = False
        obsticle['timer'] = 0

    if obsticle['type'] == 'obs_skeleton':
      obsticle['timer'] += dt
      if obsticle['timer'] < 0.125:
        enemy_mask = skeleton_masks[0]
        state = obs_skeleton1
      elif obsticle['timer'] < 0.25:
        enemy_mask = skeleton_masks[1]
        state = obs_skeleton2
      elif obsticle['timer'] < 0.3:
        enemy_mask = skeleton_masks[2]
        state = obs_skeleton3
      else:
        obsticle['timer'] = 0
        enemy_mask = skeleton_masks[0]
        state = obs_skeleton1
      obsticle['x'] -= (speed + 200) * dt

    if obsticle['type'] == 'obs_skull':
      state = obs_skull
      enemy_mask = skull_mask
      obsticle['x'] -= (speed + 300) * dt
          

    #colision
    col = colision(x, y, obsticle['x'], obsticle['y'], player_mask, enemy_mask)
    if col:
      game_over = True
    
    #delete
    if obsticle['x'] <= -200:
      to_delete.append(id)
      continue
      
    #render    
    screen.blit(state, (obsticle['x'], obsticle['y']))

      
  if to_delete:
    for obs in to_delete:
      del obsticles[obs]
      
  return obsticles, game_over

def colision(player_x, player_y, enemy_x, enemy_y, player_mask, enemy_mask):
  offset = (
    int(enemy_x - player_x),
    int(enemy_y - player_y)
  )

  return player_mask.overlap(enemy_mask, offset) is not None

def again():
  obs_start = 3
  timer_e = 0
  timer_m = 0
  timer_h = 0
  difficulty_timer = 0
  score = 0
  x = 50
  y = 100
  jump = False
  jumptime = 0
  number = 1
  obsticles = {}
  interval_m = random.randint(1, 5)
  interval_e = random.randint(2, 5)
  interval_h = random.randint(2, 6)
  return obs_start, timer_e, timer_m, timer_h, difficulty_timer, score, x, y, jump, jumptime, number, obsticles, interval_m, interval_e, interval_h
    
    
# Here ends config and begin game engine


async def main():
  global velocity, start, speed, backround_x, x, y, jump, jumptime, obsticles, obs_start, timer_e, game_over, again_timer
  global number, difficulty, difficulty_timer, timer_m, interval_m, interval_e, score, timer_h, interval_h, again_on
  global select1, select2, select3, select4, select, game_over_sound_played, high_score
  
  running = True
  play_music('assets/music/menu_music.ogg')

  while running:

    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
      if event.type == pygame.QUIT and start == True:
        running = False
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_ESCAPE:
          start = False
          play_music('assets/music/menu_music.ogg')
        if event.key == pygame.K_RETURN:
          if start == False and game_over == False:
            select = True
          if game_over == True:
            select = True
        if event.key == pygame.K_SPACE and start == True:
          if jump < 2:
            jump += 1
            jump_music.play()
        if event.key == pygame.K_DOWN and select2 == False and start == False:
          selecting_sound.play()
          select2 = True
          select1 = False
        if event.key == pygame.K_UP and select1 == False and start == False:
          selecting_sound.play()
          select1 = True
          select2 = False
        if event.key == pygame.K_RIGHT and select4 == False and game_over == True:
          selecting_sound.play()
          select4 = True
          select3 = False
        if event.key == pygame.K_LEFT and select3 == False and game_over == True:
          selecting_sound.play()
          select3 = True
          select4 = False  

      if event.type == pygame.MOUSEBUTTONDOWN:
        touch_x, touch_y = event.pos
        print(touch_x, touch_y)
        
        if (touch_x >= 15 and touch_x <= 55) and (touch_y >= 15 and touch_y <= 45) and start == True:
          start = False
        elif start == False and game_over == False and (touch_x >= 345 and touch_x <= 457) and (touch_y >= 273 and touch_y <= 307):
          selecting_sound.play()
          select1 = True
          select2 = False
          select = True
        elif start == False and game_over == False and (touch_x >= 345 and touch_x <= 457) and (touch_y >= 313 and touch_y <= 349):
          selecting_sound.play()
          select1 = False
          select2 = True
          select = True
          
        elif game_over == True and (touch_x >= 245 and touch_x <= 372) and (touch_y >= 322 and touch_y <= 373):
          select4 = False
          select3 = True
          select = True
        elif game_over == True and (touch_x >= 438 and touch_x <= 564) and (touch_y >= 322 and touch_y <= 373):
          select4 = True
          select3 = False
          select = True
          
        elif start == True:
          if jump < 2 and start == True:
            jump += 1
            jump_music.play()
 
      if event.type == pygame.JOYBUTTONDOWN or event.type == pygame.JOYHATMOTION or event.type == pygame.JOYAXISMOTION:
        if jump < 2:
          jump += 1
          jump_music.play()

    mouse_x, mouse_y = pygame.mouse.get_pos()
    if start == False and game_over == False and (mouse_x >= 345 and mouse_x <= 457) and (mouse_y >= 273 and mouse_y <= 307):
      if select2 == True:
        selecting_sound.play()
      select1 = True
      select2 = False
    elif start == False and game_over == False and (mouse_x >= 345 and mouse_x <= 457) and (mouse_y >= 313 and mouse_y <= 349):
      if select1 == True:
        selecting_sound.play()
      select1 = False
      select2 = True

    elif game_over == True and (mouse_x >= 245 and mouse_x <= 372) and (mouse_y >= 322 and mouse_y <= 373):
      if select4 == True:
        selecting_sound.play()
      select4 = False
      select3 = True
    elif game_over == True and (mouse_x >= 438 and mouse_x <= 564) and (mouse_y >= 322 and mouse_y <= 373):
      if select3 == True:
        selecting_sound.play()
      select4 = True
      select3 = False 
          

    backround_x = render_backround(image, speed, dt, backround_x)
    screen.blit(light_overlay, (0, 0), special_flags=pygame.BLEND_RGB_ADD)

    if start == False and game_over == False:
      screen.blit(bird, (x, y))
      screen.blit(heading, (200, 10))
      
      if select1 == True:
        screen.blit(menu1, (250, 150))
        if select == True:
          select_sound.play()
          start = True
          select = False
          play_music('assets/music/backround_music.ogg')
          
      if select2 == True:
        screen.blit(menu2, (250, 150))
        if select == True:
          select_sound.play()
          select = False
          sys.exit()
        
      
    
    if start == True:
      score += 2 * dt
      text1 = font1.render(str(round(score, 1)), False, (250, 250, 250))
      difficulty_timer += dt
      screen.blit(text1, (395, 20))
      screen.blit(pause_button, (15, 15))
      y, jump, jumptime, player_mask = render_flappy(dt, x, y, gravity, jump, jumptime)
      
      if difficulty_timer < 20:
        obsticles, number, timer_e, interval_e = obsticles_easy(timer_e, number, obsticles, dt, interval_e, difficulty_timer)
      if difficulty_timer >= 20:
        obsticles, number, timer_m, interval_m = obsticles_medium(timer_m, number, obsticles, dt, interval_m, difficulty_timer)
      if difficulty_timer > 50:
        obsticles, number, timer_h, interval_h = obsticles_hard(timer_h, number, obsticles, dt, interval_h, difficulty_timer)
      
      obsticles, game_over = render_obs(obsticles, dt, speed, player_mask, x, y, game_over)
      
    if game_over == True:
      pygame.mixer.music.stop()
      if game_over_sound_played == False:
        game_over_music.play()
        game_over_sound_played = True
        
      start = False
      again_timer += dt
      screen.blit(game_over_image, (196, 5))
      if score > high_score:
        high_score = score
      if again_timer > 2:
        text4 = font2.render(f'Your score: {round(score)}', False, (250, 250, 250))
        text5 = font3.render(f'Highest score: {round(high_score)}', False, (250, 250, 250))
        screen.blit(text4, (346, 35))
        screen.blit(text5, (360, 25))
      if again_timer > 3:
        if select4 == True:
          screen.blit(to_menu_button, (208, 250))
          screen.blit(retry_button_selected, (403, 250))
            
        elif select3 == True:  
          screen.blit(retry_button, (403, 250))
          screen.blit(to_menu_button_selected, (208, 250))

        if select == True:
          if select3 == True:
            select_sound.play()
            start = False
            game_over = False
            select = False
            obs_start, timer_e, timer_m, timer_h, difficulty_timer, score, x, y, jump, jumptime, number, obsticles, interval_m, interval_e, interval_h = again()
            play_music('assets/music/menu_music.ogg')

          elif select4 == True:
            select_sound.play()
            again_on = True
            select = False
        
        if again_on == True:
          obs_start, timer_e, timer_m, timer_h, difficulty_timer, score, x, y, jump, jumptime, number, obsticles, interval_m, interval_e, interval_h = again()
          game_over = False
          again_on = False
          start = True
          again_timer = 0
          game_over_sound_played = False
          play_music('assets/music/backround_music.ogg')

    if start == True and (y > 320 or y < -20):
      game_over = True

    
    fps_text = font3.render(f"FPS: {clock.get_fps():.1f}", True, (255, 255, 255))
    screen.blit(fps_text, (740, 10))

    await asyncio.sleep(0)
    pygame.display.update()
    

asyncio.run(main())
  