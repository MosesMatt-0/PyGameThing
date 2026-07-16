import pygame
from time import time
#CONFIG
Directory = "/Users/moses/Program/pygame"
Debug = True
#CONFIG
pygame.init()
canvas = pygame.display.set_mode((1000,800))
pygame.display.set_caption("Window!")
#
RectangleX=250
RectangleY=300
#
Rectangle=pygame.Rect(RectangleX, RectangleY, 500, 200)
#
CursorImage = pygame.image.load(Directory+"/Cursor.png")
#
pygame.font.init()
Currentfont = pygame.font.SysFont('Helvetica', 58)
FpsFont = pygame.font.SysFont('Helvetica', 15)
#
TimeKeep=time()
TimeOneKeep=TimeKeep
TimeIncreaseIteration=0
#
canvas.fill((0, 0, 0))
FpsInputRectangle=pygame.Rect(200, 300, 0, 0)
canvas.blit(Currentfont.render("FPS: ", False, (200, 200, 200)), FpsInputRectangle)
pygame.display.update()
#
KeyJustEntered = False
KeyDown = False
KeyDDown = False
ShouldSaveCursor = False
#Get FPS
def PromptForFps():
    FpsString = ""
    while True:
            #TO-DO: Make if, elif ... else into exec while/for
            for event in pygame.event.get():
                if event.type == pygame.WINDOWCLOSE:
                    pygame.quit()
                    break
            try:
                event.key
                KeyJustEntered = not KeyDown
                KeyDown = True
            except:
                KeyJustEntered=False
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
                elif event.key == pygame.K_RETURN:
                    try:
                        if int(FpsString) > 0:
                            break
                    except:
                        0
            canvas.fill((0, 0, 0))
            canvas.blit(Currentfont.render("FPS: "+FpsString, False, (200, 200, 200)), FpsInputRectangle)
            pygame.display.update()
    file = open(Directory+"/save.txt", "w")
    file.write(FpsString)
    file.close()
    return int(FpsString)
#
PrevFps=open(Directory+"/save.txt", "r").read()
if PrevFps=="":
    TargetFPS=PromptForFps()
else:
    TargetFPS=int(PrevFps)
TargetInverseFPS=1/TargetFPS
FPS_CTRL=5999*TargetInverseFPS
Speed = 220*TargetInverseFPS
msPerFrame=None
KeyDown = False
#main loop
while True:
    TimeIncreaseIteration+=1
    if (TimeIncreaseIteration >= FPS_CTRL):
        if (TargetInverseFPS+TimeKeep<=time()):
            TimeIncreaseIteration=0
            canvas.fill((0, 0, 0))
            if Debug:
                canvas.blit(FpsFont.render("FPS: "+str(round(1/(time()-TimeKeep)))+" MSPF: "+str(msPerFrame), False, (200, 200, 200)), pygame.Rect(0, 0, 1000, 1000))
            TimeKeep=time()
            for event in pygame.event.get():
                if event.type == pygame.WINDOWCLOSE:
                    pygame.quit()
                    break
            Rectangle=pygame.Rect(RectangleX, RectangleY, 500, 200)
            try:
                event.key
                KeyJustEntered = not KeyDown
                KeyRDown = True
            except:
                KeyJustEntered=False
                KeyRDown=False
            if True in pygame.key.get_pressed():
                try:
                    if (event.key == pygame.K_ESCAPE):
                        pygame.quit()
                        break
                    elif (event.key == pygame.K_UP):
                        if RectangleY-Speed>=0:
                            RectangleY-=Speed
                        else:
                            RectangleY = 0
                        KeyDDown = False
                    elif (event.key == pygame.K_DOWN):
                        if RectangleY+Speed<=600:
                            RectangleY+=Speed
                        else:
                            RectangleY = 600
                        KeyDDown = False
                    elif event.key == pygame.K_BACKSPACE and not KeyDown:
                        TargetFPS = PromptForFps()
                        TargetInverseFPS=1/TargetFPS
                        FPS_CTRL=1000*TargetInverseFPS
                        Speed = 220*TargetInverseFPS
                        KeyDown = True
                        KeyDDown = False
                    elif event.key == pygame.K_d and not KeyDDown: 
                        KeyDDown = True
                        Debug = not Debug
                    elif event.key == pygame.K_r and KeyRDown:
                        ShouldSaveCursor = not ShouldSaveCursor
                        if ShouldSaveCursor:
                            CursorStates = []
                        print(CursorStates)
                    elif event.key == pygame.K_l:
                        for i in range(len(CursorStates)):
                            pygame.mouse.set_pos(CursorStates[i])
                except:
                    1
                pygame.draw.rect(canvas, (100, 100, 100), Rectangle)
            else:
                KeyDown = False
                canvas.blit(Currentfont.render("C'mon, press a key.", False, (255, 255, 255)), Rectangle)
            #
            pygame.mouse.set_visible(False)
            CurrentMousePos=pygame.mouse.get_pos()
            if ShouldSaveCursor:
                CursorStates.append(CurrentMousePos)
            canvas.blit(CursorImage, pygame.Rect(CurrentMousePos[0]-15, CurrentMousePos[1]-15, 30, 30))
            #
            if pygame.mouse.get_pressed()[0]:
                if CurrentMousePos[0] <= 500:
                    RectangleX = CurrentMousePos[0]
                if CurrentMousePos[1] <= 600:
                    RectangleY = CurrentMousePos[1]
            #
            pygame.display.update()
            #
            msPerFrame=round(1000*(time()-TimeKeep), 5)