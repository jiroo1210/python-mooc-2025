import pygame
import random
class Monster:
    def __init__(self):
        self.x_position=0
        self.y_position=0
        self.window = pygame.display.set_mode((640, 480))
    def load_monster(self):
        self.monster_images=[]
        for i in range(random.randint(2,10)):
            monster= pygame.image.load("monster.png")
            x_monster=random.randint(200,640-monster.get_width())
            y_monster=random.randint(100,480-monster.get_height())
            self.monster_images.append(([x_monster,y_monster],monster))
 
        self.monster_positions=[]
        for i in range(len(self.monster_images)):
            x_monster=self.monster_images[i][0][0]
            y_monster=self.monster_images[i][0][1]
            self.monster_positions.append([x_monster,y_monster])
 
    def draw_monsters(self):
        monster= pygame.image.load("monster.png")
        for positions in self.monster_positions:
            x_monster=positions[0]
            y_monster=positions[1]
            self.window.blit(monster,(x_monster,y_monster))
class Coin:
    def __init__(self):
        self.window = pygame.display.set_mode((640, 480))
        self.position=[-100,-100]
    def load_coin(self):
        coin=pygame.image.load("coin.png")
        self.window.blit(coin,(self.position[0],self.position[1]))
        pygame.display.flip()
    def collect_coin(self,argument):
        if argument==True:
            self.position[0]=-100
            self.position[1]=-100
    def spawn_new_coin(self):
        coin=pygame.image.load("coin.png")
        if self.position[0]==-100:
            x=random.randint(0,640-coin.get_width())
            y=random.randint(0,480-coin.get_height())
            self.position[0]=x
            self.position[1]=y
    
class RobotKiller:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((640, 480))
        pygame.display.set_caption("MONSTER KILLER")
        self.monster=Monster()
        self.monster.load_monster()
        self.robot_x=0
        self.robot_y=0
        self.coin=Coin()
        self.coins_collected=0
        self.help_draw=False
        self.kills=0
        self.main_loop()
 
    def main_loop(self):
        while True:
            self.check_events()
            self.drawing_everything()
            if len(self.monster.monster_positions)==0:
                if abs(self.robot_x-self.coin.position[0])>5 and abs(self.robot_y-self.coin.position[1])>5:
                    self.coin.spawn_new_coin()
                    self.coin.load_coin()
                else:
                    self.coin.collect_coin(True)
                    self.coins_collected+=1
                    self.monster.load_monster()
    
    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type==pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.move("left")
                if event.key == pygame.K_RIGHT:
                    self.move("right")
                if event.key == pygame.K_UP:
                    self.move("up")
                if event.key == pygame.K_DOWN:
                    self.move("down")
            if event.type==pygame.MOUSEBUTTONDOWN:
                if abs(event.pos[0]-20)<60 and abs(event.pos[1]-20)<60:
                    self.help_draw=True
                else:
                    self.help_draw=False
    def drawing_everything(self):
        self.window.fill((255,255, 255))
        self.monster.draw_monsters()
        game_font = pygame.font.SysFont("Arial", 24)
        text = game_font.render(f"Coins: {self.coins_collected}", True, (255, 0, 0))
        self.window.blit(text, (500, 0))
        text3 = game_font.render(f"Kills: {self.kills}", True, (255, 0, 0))
        self.window.blit(text3, (500, 30))
        robot=pygame.image.load("robot.png")
        self.window.blit(robot,(self.robot_x,self.robot_y))
        if self.help_draw==False:
            text2 = game_font.render(f"Click here for help", True, (255, 0, 0))
            self.window.blit(text2, (20, 20))
        if self.help_draw:
            full_text="Go on top of the monsters\nto eat them and then\ncollect the coin\nBe careful, one monster\nis stronger than\nthe others.\nClick again to make me\ndissapear"
            sentences=full_text.split("\n")
            a=0
            for sentence in sentences:
                sentence=game_font.render(sentence,True,(255,0,0))
                self.window.blit(sentence, (100, 0+a))
                a+=20
        pygame.display.flip()
 
    def move(self,direction):
        robot_old_x=self.robot_x
        robot_old_y=self.robot_y
        
        move_y=0
        move_x=0
        if direction == "left":
            move_x=-20
        if direction == "right":
            move_x=20
        if direction == "up":
            move_y=-20
        if direction == "down":
            move_y=20
        
        robot_new_x=robot_old_x+move_x
        robot_new_y=robot_old_y+move_y
        if len(self.monster.monster_positions)==1:
            positions=self.monster.monster_positions[0]
            if abs(positions[0]-robot_new_x)<20 and abs(positions[1]-robot_new_y)<20:
                self.monster.monster_positions.pop(0)
                self.kills+=1
        else:
            for i in range(len(self.monster.monster_positions)-1):
                positions=self.monster.monster_positions[i]
                if abs(positions[0]-robot_new_x)<20 and abs(positions[1]-robot_new_y)<20:
                    self.monster.monster_positions.pop(i)
                    self.kills+=1
        self.robot_x+=move_x
        self.robot_y+=move_y
        self.drawing_everything()
 
if __name__ == "__main__":
    RobotKiller()