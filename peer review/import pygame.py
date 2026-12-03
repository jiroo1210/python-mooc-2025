import pygame
from random import randint
 
class CoinGame :
    def __init__(self) :
        pygame.init()
 
        self.load_images()
 
        self.width, self.height = 640, 480
        self.window = pygame.display.set_mode((self.width + 100, self.height + 100))
        # I added extra space to be aware of what is "game space" and what is
        # "rules space", so that the coins don't appear where 
 
        self.item_positions()
        # stores the initial item positions in self.items
        self.directions_status()
        # dictionary for both the robot (4 keys) and the monster (1 key)
 
        self.game_font = pygame.font.SysFont("Arial", 24)
        pygame.display.set_caption("Coin Game")
 
        self.clock = pygame.time.Clock()
 
        self.coins = 0
 
        self.main_loop()
    
    def load_images(self) :
        self.images = []
        for name in ["coin", "door", "door", "monster", "robot"] :
            self.images.append(pygame.image.load(f"{name}.png"))
    
    def item_positions(self) :
        self.items = [self.coin_position(),
                    [50, 200],
                    [600, 400],
                    [400, 300],
                    [self.width//2 + 100, self.height//1.5 + 100]]
        # order is the same as for self.images
    
    def coin_position(self) :
        max_x = self.width - self.images[0].get_width() + 100
        max_y = self.height - self.images[0].get_height() + 100
        return [randint(0, max_x), randint(100, max_y)]
 
    def directions_status(self) :
            self.directions = {"left" : False, "right" : False, "up" : False, "down" : False,
                                "M_left" : True}
    
    def main_loop(self) :
        while True :
            self.check_events()
            self.encounter()
            self.robot_move()
            self.open_door()
            self.monster_move()
            self.get_coin()
            self.draw_map()
            
            self.clock.tick(60)
    
    def check_events(self) : 
        for event in pygame.event.get() :
            if event.type == pygame.KEYDOWN :
                if event.key == pygame.K_LEFT :
                    self.directions["left"] = True
                if event.key == pygame.K_RIGHT :
                    self.directions["right"] = True
                if event.key == pygame.K_UP :
                    self.directions["up"] = True
                if event.key == pygame.K_DOWN :
                    self.directions["down"] = True
 
                if event.key == pygame.K_ESCAPE:
                    exit()
                if event.key == pygame.K_F2 :
                    self.coins = 0
                    self.item_positions()
            
            if event.type == pygame.KEYUP :
                if event.key == pygame.K_LEFT :
                    self.directions["left"] = False
                if event.key == pygame.K_RIGHT :
                    self.directions["right"] = False
                if event.key == pygame.K_UP :
                    self.directions["up"] = False
                if event.key == pygame.K_DOWN :
                    self.directions["down"] = False
 
            if event.type == pygame.QUIT :
                exit()
    
    def draw_map(self) :
        self.window.fill((0, 0, 0))
        for i in range(len(self.images)) :
            self.window.blit(self.images[i], (self.items[i][0], self.items[i][1]))
        
        coins_text = self.game_font.render(f"Coins: {self.coins}", True, (255, 255, 0))
        self.window.blit(coins_text, (25, 15))
 
        esc_text = self.game_font.render("Esc = exit game", True, (0, 0, 255))
        self.window.blit(esc_text, (25, 50))
        new_text = self.game_font.render("F2 = new game", True, (0, 0, 255))
        self.window.blit(new_text, (550, 50))
        rules_text = self.game_font.render("Collect 10 Coins, Evade the Monster", True, (255, 0, 0))
        self.window.blit(rules_text, (200, 15))
        hint_text = self.game_font.render("Try using the Doors!", True, (0, 230, 230))
        self.window.blit(hint_text, (200, 50))
 
        if self.win() :
            win_text = self.game_font.render("Congratulations!!!", True, (0, 0, 0))
            win_x = (self.width + 100) // 2 - win_text.get_width() // 2
            win_y = (self.height + 100) // 2 - win_text.get_height() // 2
            pygame.draw.rect(self.window, (255, 255, 0), (win_x - 50, win_y - 50, win_text.get_width() + 100, win_text.get_height()+ 100))
            self.window.blit(win_text, (win_x, win_y))
 
        pygame.display.flip()
    
    def robot_move(self) :
        if self.win() :
            return
        if self.directions["left"] :
            self.items[-1][0] += -2
        if self.directions["right"] :
            self.items[-1][0] += 2
        if self.directions["up"] :
            self.items[-1][1] += -2
        if self.directions["down"] :
            self.items[-1][1] += 2
    
    def monster_move(self) :
        if self.win() :
            return
 
        if self.directions["M_left"] :
            self.items[-2][0] -= 3
            if self.items[-2][0] <= 0 :
                self.directions["M_left"] = False
        
        else : # the Monster only move from right to left
            self.items[-2][0] += 3
            if self.items[-2][0] + self.images[-2].get_width() >= self.width + 100 :
                self.directions["M_left"] = True
        # The idea is that the monster is a sort of barrier between the top and the bottom
        # of the map
 
    def get_coin(self) :
        coin_x, coin_y = tuple(self.items[0])
        robot_x, robot_y = tuple(self.items[-1])
        coin_width, coin_height = self.images[0].get_width(), self.images[0].get_height()
        robot_width, robot_height = self.images[-1].get_width(), self.images[-1].get_height()
 
        coin_middle_x, coin_middle_y = coin_x + coin_width // 2, coin_y + coin_height //2
        robot_middle_x, robot_middle_y = robot_x + robot_width // 2, robot_y + robot_height //2
 
        if abs(robot_middle_x - coin_middle_x) <= (robot_width + coin_width) / 3 :
            if abs(robot_middle_y - coin_middle_y) <= (robot_height + coin_height) / 3 :
                self.items[0] = self.coin_position()
                self.coins += 1 
        
        # If the first coin appears and overlaps with the robot it appears as if the player
        # starts with 1 Coin. To fix this, the drafting of the position of the coin would need
        # to exclude the ones that overlap with the robot's position.
    
    def encounter(self) :
        monster_x, monster_y = tuple(self.items[-2])
        robot_x, robot_y = tuple(self.items[-1])
        monster_width, monster_height = self.images[-2].get_width(), self.images[-2].get_height()
        robot_width, robot_height = self.images[-1].get_width(), self.images[-1].get_height()
 
        monster_middle_x, monster_middle_y = monster_x + monster_width // 2, monster_y + monster_height //2
        robot_middle_x, robot_middle_y = robot_x + robot_width // 2, robot_y + robot_height //2
 
        if abs(robot_middle_x - monster_middle_x) <= (robot_width + monster_width) / 3 :
            if abs(robot_middle_y - monster_middle_y) <= (robot_height + monster_height) / 3 :
                self.coins = 0
                self.item_positions()
    
    def open_door(self) :
        door1_x, door1_y = tuple(self.items[1])
        door2_x, door2_y = tuple(self.items[2])
        robot_x, robot_y = tuple(self.items[-1])
        door_width, door_height = self.images[1].get_width(), self.images[1].get_height()
        # both doors are the same image
        robot_width, robot_height = self.images[-1].get_width(), self.images[-1].get_height()
 
        door1_middle_x, door1_middle_y = door1_x + door_width // 2, door1_y + door_height //2
        door2_middle_x, door2_middle_y = door2_x + door_width // 2, door2_y + door_height //2
 
        robot_middle_x, robot_middle_y = robot_x + robot_width // 2, robot_y + robot_height //2
 
        if abs(robot_middle_x - door1_middle_x) <= (robot_width + door_width) / 4 :
            if abs(robot_middle_y - door1_middle_y) <= (robot_height + door_height) / 4 :
                self.items[-1] = [600, 400 + robot_height]
        
        if abs(robot_middle_x - door2_middle_x) <= (robot_width + door_width) / 4 :
            if abs(robot_middle_y - door2_middle_y) <= (robot_height + door_height) / 4 :
                self.items[-1] = [50, 200 - robot_height]
        # The overlap between the robot and the door and the robot needs to be a bit bigger
        # than with the monster or the coin, so as to reduce accidental teleporting
    
    def win(self) :
        return self.coins >= 10 
    
if __name__ == "__main__" :
    CoinGame()