import pygame as pg
from random import *
import time

pg.init()
pg.mixer.init()
combo_num = 0
sound = pg.mixer.Sound("Snowball-hit-sound-effect.mp3")#imports the snowball breaking sound
sound_win = pg.mixer.Sound("Record (online-voice-recorder.com).mp3")#imports the new highscore sound (wassim's voice)

sound_background = pg.mixer.Sound("0055. Christmas - AShamaluevMusic.mp3")#loads the background music
pg.mixer.Sound.play(sound_background, loops=100000)#plays the background music on loop 100000 times
WIDTH = 500 #the width of the in game display 

HEIGHT = 500 #the height of the in game display

high_score = 0

time_to_click = 3

screen = pg.display.set_mode((WIDTH, HEIGHT)) #defines the screen surface (is the only surface)

pg.display.set_caption("Snowball Fight")#sets the caption to "Snowball Fight"

colourbg = [0,110,200] #the colour of the background

game_is_going = True #this controls the while loop of this code, it turns false if the user runs out of time. If it turns false it ends the while loop and the end screen shows

screen.fill(colourbg)#fills the screen

count_num = 3#how much time is left to click on a circle

BebasNeue = pg.font.Font("BebasNeue-Regular (1).ttf", 40)#sets up the font

text = BebasNeue.render("Break the snowballs!", True, "white")#the top text that says "Break the snowballs!"

counter = BebasNeue.render(str(count_num), True, "white")#the counter on the snowballs that tells the user how much time user have left to break it.

textrect = text.get_rect() #makes a rectangle for the "break the snowballs!" text

textrect.centerx = WIDTH/2 #centers the "Break the snowballs!" text


circ_y = [] #this list is the list of y coordinates for the snowballs
circ_x = [] #this list is the list of x coordinates for the snowballs

colour1 = [180, 200, 205] #this is the colour of the snowballs

#add a background image of the sky instead of just blue
def draw_bg():
  """Draws the background, including snowman and text"""
  global text

  
  screen.fill(colourbg)
  festive_bg = pg.image.load("winter-snowy-landscape-with-pines-and-rocky-mountains-background-cartoon-illustration-vector.jpg")#loads background image
  festive_bg = pg.transform.scale(festive_bg, (500,500))#scales background image
  screen.blit(festive_bg, (0,0))#positions background image
  pg.draw.rect(screen, (20,20,255), (100,0,300,40))#the box under the title text
  pg.draw.circle(screen, (240,240,240), (250,300), 40)#the three balls of the snowman
  pg.draw.circle(screen, (240,240,240), (250,250), 30)
  pg.draw.circle(screen, (240,240,240), (250,210), 25)
  pg.draw.circle(screen, (0,0,0), (240,200), 3)#the two eyes of the snowman
  pg.draw.circle(screen, (0,0,0), (260,200), 3)
  pg.draw.polygon(screen, (240,165,0), ((248,203), (251,203), (250,213)))#the nose of the snowman
  for x in range(3):#for loop to draw the black coals of the snowmans "buttons"
    pg.draw.line(screen, (0,0,0), (250,230+(x*20)), (250 ,235+(x*20)), 5)
  hat = pg.image.load("christmas-hat-png-15.png")#these 3 lines are for the snowmans hat
  hat = pg.transform.scale(hat, (50,50))
  screen.blit(hat, (240,165))
  screen.blit(text, textrect)#break the snowballs text


def drawcircl():
  """Draws a circle (snowball) and everything related to it"""
  global mouse_x
  global mouse_y
  global left_clicked
  global circ_x
  global circ_y
  global counter
  global counter_rect
  global start_time
  global combo_num
  circ_x.append(randint(35,465))#creates the random coordinates of the new snowball and adds them to the two lists
  circ_y.append(randint(35,465))

  pg.draw.circle(screen, colour1, (circ_x[len(circ_x)-1],circ_y[len(circ_y)-1]), 25)#draws the snowball

  counter = BebasNeue.render(str(count_num), True, "white")#the time left text on the snowball

  counter_rect = counter.get_rect()#makes a rectangle for the counter
  counter_rect.centerx = circ_x[len(circ_x)-1]#puts the counter on the snowball
  counter_rect.centery = circ_y[len(circ_y)-1]+2#this plus two just made it look more centered to me

  combo = BebasNeue.render(str(combo_num), True, "blue")#the number in the bottum left that counts how many snowballs the user has clicked

  combo_rect = combo.get_rect()#makes a rectangle for the combo score
  combo_rect.centerx = 20#these two lines position the combo score
  combo_rect.centery = 450


  screen.blit(combo, combo_rect)#place the combo score
  screen.blit(counter, counter_rect)#place the time left
  start_time = time.time()#saves the time when the snowball is created

mouse_x = 0#the x coordinate of the mouse
mouse_y = 0#the y coordinate of the mouse

left_clicked = False #True if the user is clicking the left mouse button, false otherwise

round = 1#this makes it so that the game only spawns 3 balls the first time.
def game_play():
  """this runs basically the whole game (its here for the play again button)"""
  global game_is_going
  global counter_rect
  global left_clicked
  global round
  global count_num
  global time_to_click
  global counter
  global mouse_x
  global mouse_y
  global combo_num
  global high_score
  global circ_x
  global circ_y
  while game_is_going == True:
    """the main loop that runs the game, if the user doesn't break the snowballs in time this loop will end"""
    global counter_rect
    if count_num < 0:#ends the game if the user doesn't click the snowball in time
      game_is_going = False
    for event in pg.event.get():#code for the mouse clicks
      if event.type == pg.QUIT:#quit by closing
          pg.quit()
          exit()
      if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:#quit by pressing escape key
          pg.quit()
          exit()
      if event.type == pg.MOUSEMOTION:
          mouse_x, mouse_y = pg.mouse.get_pos()
      if event.type == pg.MOUSEBUTTONDOWN:
          left_clicked = pg.mouse.get_pressed()[0]
    if round == 1:#this if statement makes this line only run the first time through so that it only spawns the 3 circles the first time
      draw_bg()
      drawcircl()
      drawcircl()
      drawcircl()
      round += 1
    if round >= 12:#increases the difficulty after 12 rounds (10 snowballs, because of how i coded this it starts at round two by the time the user can click something)
      time_to_click = 2#this is the amount of seconds the user has to click the snowball
    for circ in range(len(circ_x)):#this for loop makes it so that it does all these things for each snowball
      count_num = int((time_to_click+1)-(time.time()-start_time))#calculates the amount of time left to click
      counter_rect = counter.get_rect()#makes a rectangle
      counter_rect.centerx = circ_x[0]#these two center the text on the ball
      counter_rect.centery = circ_y[0]+2
      pg.draw.circle(screen, colour1, (circ_x[circ], circ_y[circ]), 25)
      counter = BebasNeue.render(str(count_num), True, "white")#these lines make the counter and related things
      screen.blit(counter, counter_rect)
      if time.time() >= start_time+time_to_click:#this makes it so that when the user runs out of time the game ends
        game_is_going = False
      if left_clicked:#these two if statements check if the mouse is clicked and then check if its clicked on the right thing, I made it two if statements to fix a problem with clicking and then hovering over the snowball (the else statement is part of that)
        if mouse_x >= (circ_x[circ]-25) and mouse_x <= (circ_x[circ]+25) and mouse_y >= (circ_y[circ]-25) and mouse_y <= (circ_y[circ]+25):
          #all this code inside the if statement is for when a snowball is broken
          pg.mixer.Sound.play(sound)#plays the sound
          draw_bg()
          combo_num += 1
          round += 1
          circ_x.remove(circ_x[circ])
          circ_y.remove(circ_y[circ])
          drawcircl()
          left_clicked = False
        else:
          left_clicked = False
    pg.display.update()#keeps the display updating

  #this code runs after the user loses
  screen.fill((255,255,255))
  #this is all text for the loss
  end = BebasNeue.render("You lost the snowball fight", True, "green")
  if combo_num == 1:#this if else just makes the grammar good "snowballs" "snowball"
    end_score = BebasNeue.render(f"You broke {str(combo_num)} snowball", True, "red")
  else:
    end_score = BebasNeue.render(f"You broke {str(combo_num)} snowballs", True, "red")

  if combo_num > high_score:#if the new score is higher then the highscore it replaces the highscore and plays a cool sound
    pg.mixer.Sound.play(sound_win)
    high_score = combo_num
  high_score_text = BebasNeue.render(f"Highscore: {str(high_score)}", True, "grey")#the highscore text

  #making the a rectangle and centering it for the highscore text
  high_score_rect = high_score_text.get_rect()
  high_score_rect.centerx = 250
  high_score_rect.centery = 350

  #making the a rectangle and centering it for the end score text
  end_score_rect = end_score.get_rect()
  end_score_rect.centerx = 250
  end_score_rect.centery = 290
  end_rect = end.get_rect()
  end_rect.centerx = 250
  end_rect.centery = 250

  screen.blit(end, end_rect)
  screen.blit(end_score, end_score_rect)
  screen.blit(high_score_text, high_score_rect)

  while game_is_going == False:
    """keeps the programm running on the lose screen, and checks for clicks"""
    restart_button = BebasNeue.render("Play Again", True, "grey")#these 5 lines are for the play again button
    restart_button_rect = restart_button.get_rect()
    restart_button_rect.centerx = 250
    restart_button_rect.centery = 190
    screen.blit(restart_button, restart_button_rect)
    for event in pg.event.get():#the code for the clicks
      if event.type == pg.QUIT:#quit by closing
        pg.quit()
        exit()
      if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:#quit by pressing escape key
        pg.quit()
        exit()
      if event.type == pg.MOUSEMOTION:
        mouse_x = pg.mouse.get_pos()[0]
        mouse_y = pg.mouse.get_pos()[1]
      if event.type == pg.MOUSEBUTTONDOWN:
        left_clicked = pg.mouse.get_pressed()[0]
      if left_clicked:#the code for if the user clicks play again
        if mouse_x >= 100 and mouse_x <= 400 and mouse_y >= 150 and mouse_y <= 250:
          #resets some variables and runs the game_play() function which basically restarts the game
          combo_num = 0
          count_num = 3
          round = 1
          circ_x = []
          circ_y = []
          time_to_click = 3
          game_is_going = True
          game_play()
        else:
          left_clicked = False
    pg.display.update()#keeps the display updating

game_play()#without this the game will never start