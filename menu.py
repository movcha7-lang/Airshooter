import json
import pygame as pg



class MenuScreen:
    def __init__(self, planename):
        self.plane = self.getplane()


    def getplane(self):
        with open("playerinfo.json", "r") as file:
            data = json.load(file)
        return pg.image.load(f"{data["Transport"]},jpg")


    def handle(self, screen):
        screen.blit(self.plane, (100,100))