import json 
import pygame as pg
import ending, game, inventory, menu, shop



pg.init()
screen = pg.display.set_mode((1000,750))


screens = {"Menu": menu.MenuScreen(),
           "Ending": ending.EndScreen(),
           "Game": game.GameScreen(),
           "Inv.": inventory.InvScreen(),
           "Shop": shop.ShopScreen()}

window = "Menu"

running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    screens[window].handle(screen)


    pg.display.flip()
pg.quit()