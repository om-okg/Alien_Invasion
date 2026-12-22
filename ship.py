import pygame

class Ship:

 def __init__(self,ai_game):
  self.screen = ai_game.screen
  self.settings = ai_game.settings
  #speed update
  self.screen_rect =  ai_game.screen.get_rect()

  self.image = pygame.image.load('images/ship.bmp')
 
  # Shrink to 12.5% (or pass exact (width, height) pixels)
  self.new_size = (self.image.get_width() // 6, self.image.get_height() // 6)
  self.image = pygame.transform.smoothscale(self.image, self.new_size)

 
  self.rect = self.image.get_rect()
  self.rect.midbottom = self.screen_rect.midbottom

  #speed change
  self.x = float(self.rect.x)
  self.y = float(self.rect.y)

  self.move_right = False
  self.move_left = False

 #code added for up down
  self.move_up = False
  self.move_down = False
 
 def update(self):
  #update the ship's x value not the rect
  if self.move_right and self.rect.right < self.screen_rect.right:
   self.x+=self.settings.ship_speed
  if self.move_left and self.rect.left > 0:
   self.x-=self.settings.ship_speed
 
  #code added for up down  
  #update the ship's y value, not rect
  if self.move_up and self.rect.top > 0:
   self.y-=self.settings.ship_speed
  if self.move_down and self.rect.bottom < self.screen_rect.bottom:
   self.y+=self.settings.ship_speed

  


  self.rect.x = self.x   
  self.rect.y = self.y #code added for up down

 def blitme(self):
  self.screen.blit(self.image,self.rect)
