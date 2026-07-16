import pygame
from time import time
from os import curdir
pygame.init()
canvas = pygame.display.set_mode((1000,800))
pygame.display.set_caption("Window!")
#
RectangleX=250
RectangleY=300
#
Rectangle=pygame.Rect(RectangleX, RectangleY, 500, 200)
#
TargetFPS=0
TargetInverseFPS=0
FPS_CTRL=0
#
pygame.font.init()
Currentfont = pygame.font.SysFont('Helvetica', 60)
FpsFont = pygame.font.SysFont('Helvetica', 15)
#
TimeKeep=time()
TimeOneKeep=TimeKeep
TimeIncreaseIteration=0
#
canvas.fill((0, 0, 0))
FpsString = ""
FpsInputRectangle=pygame.Rect(200, 300, 0, 0)
canvas.blit(Currentfont.render("FPS: ", False, (200, 200, 200)), FpsInputRectangle)
pygame.display.update()
#
KeyJustEntered = False
KeyDown = False
#Get FPS
if True:
    PrevFps=open(curdir+"/save.txt", "r").read()
    if PrevFps=="":
        while True:
            #TO-DO: Make if, elif ... else into exec while/for
            for event in pygame.event.get():
                1
            try:
                event.key
                KeyJustEntered = not KeyDown
                KeyDown = True
            except AttributeError:
                KeyDown=False
            if KeyJustEntered:
                if (event.key == pygame.K_0):
                    FpsString+="0"
                elif (event.key == pygame.K_1):
                    FpsString+="1"
                elif (event.key == pygame.K_2):
                    FpsString+="2"
                elif (event.key == pygame.K_3):
                    FpsString+="3"
                elif (event.key == pygame.K_4):
                    FpsString+="4"
                elif (event.key == pygame.K_5):
                    FpsString+="5"
                elif (event.key == pygame.K_6):
                    FpsString+="6"
                elif (event.key == pygame.K_7):
                    FpsString+="7"
                elif (event.key == pygame.K_8):
                    FpsString+="8"
                elif (event.key == pygame.K_9):
                    FpsString+="9"
                else:
                    break
            canvas.fill((0, 0, 0))
            canvas.blit(Currentfont.render("FPS: "+FpsString, False, (200, 200, 200)), FpsInputRectangle)
            pygame.display.update()
        open(curdir+"/save.txt", "w").write(FpsString)
        TargetFPS=int(FpsString)
    else:
        TargetFPS=int(PrevFps)
TargetInverseFPS=1/TargetFPS
FPS_CTRL=10000/TargetFPS
Speed = 220/TargetFPS
msPerFrame=None
#main loop
while True:
    TimeIncreaseIteration+=1
    if (TimeIncreaseIteration >= FPS_CTRL):
        if (TargetInverseFPS+TimeKeep<=time()):
            TimeIncreaseIteration=0
            canvas.fill((0, 0, 0))
            canvas.blit(FpsFont.render("FPS: "+str(round(1/(time()-TimeKeep)))+" MSPF: "+str(msPerFrame), False, (200, 200, 200)), pygame.Rect(0, 0, 1000, 1000))
            TimeKeep=time()
            for event in pygame.event.get():
                1
            Rectangle=pygame.Rect(RectangleX, RectangleY, 500, 200)
            if True in pygame.key.get_pressed():
                try:
                    if (event.key == pygame.K_ESCAPE):
                        pygame.quit()
                        break
                    elif (event.key == pygame.K_UP and RectangleY>=0):
                        RectangleY-=Speed
                    elif (event.key == pygame.K_DOWN and RectangleY<=600):
                        RectangleY+=Speed
                except AttributeError:
                    1
                pygame.draw.rect(canvas, (100, 100, 100), Rectangle)
            else:
                canvas.blit(Currentfont.render("C'mon, press a key.", False, (255, 255, 255)), Rectangle)
            pygame.mouse.set_visible(False)
            CurrentMousePos=pygame.mouse.get_pos()
            pygame.draw.rect(canvas, (50, 50, 50), pygame.Rect(CurrentMousePos[0]-15, CurrentMousePos[1]-15, 30, 30))
            pygame.display.update()
            msPerFrame=round(1000*(time()-TimeKeep), 5)