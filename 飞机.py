import random
import sys

import pygame
import time


#玩家飞机类
class HeroPlane(pygame.sprite.Sprite):
    bullets = pygame.sprite.Group()
    def __init__(self, screen):
        #调用精灵类
        pygame.sprite.Sprite.__init__(self)
        # 玩家飞机
        self.player = pygame.image.load("玩家飞机.png")
        self.image = self.player
        self.rect = self.image.get_rect()
        self.rect.topleft = [456/2 - 100/2,600]


        # 飞机速度
        self.speed = 10
        self.screen = screen
    def key_control(self):
        key_pressed = pygame.key.get_pressed()
        if key_pressed[pygame.K_UP] or key_pressed[pygame.K_w]:

            self.rect.top = self.rect.top - self.speed
        if key_pressed[pygame.K_DOWN] or key_pressed[pygame.K_s]:

            self.rect.bottom = self.rect.bottom + self.speed
        if key_pressed[pygame.K_LEFT] or key_pressed[pygame.K_a]:

            self.rect.left = self.rect.left - self.speed
        if key_pressed[pygame.K_RIGHT] or key_pressed[pygame.K_d]:

            self.rect.right = self.rect.right + self.speed
        if key_pressed[pygame.K_SPACE]:
            bullet = Bullet(self.screen,self.rect.left,self.rect.top)
            self.bullets.add(bullet)


    def display(self):
        self.screen.blit(self.player, self.rect)
        #子弹更新坐标
        self.bullets.update()
        #显示子弹
        self.bullets.draw(self.screen)

    def update(self):
        self.key_control()
        self.display()

    @classmethod
    def clear_bullets(cls):
        cls.bullets.empty()


# 敌方飞机类

class EnemyPlane(pygame.sprite.Sprite):
    bullets = pygame.sprite.Group()
    def __init__(self, screen,bullet_group,bg_height):
        pygame.sprite.Sprite.__init__(self)
        # 敌方飞机
        self.player = pygame.image.load("小敌机.png")
        #获取矩形
        self.image = self.player
        self.rect = self.image.get_rect()
        x = random.randrange(1,456,50)
        self.rect.topleft = [x,0]
        # 飞机速度
        self.speed = 2
        self.screen = screen

        self.bullet_group = bullet_group
        self.direction = "right"



    def display(self):
        self.screen.blit(self.player, self.rect)
        self.bullet_group.draw(self.screen)
        self.rect.top = self.rect.top + self.speed
        if self.rect.top <= 50:
            self.remove()


    def auto_move(self):
        if self.direction == "right":
            self.rect.right = self.rect.right + self.speed
            if self.rect.right > 456 - 50:
                self.direction = "left"
        elif self.direction == "left":
            self.rect.right = self.rect.right - self.speed
            if self.rect.right < 0:
                self.direction = "right"

        self.rect.bottom = self.rect.bottom + self.speed

    def auto_fire(self):
        random_num = random.randint(1,20)
        if random_num == 1:
            bullet = EnemyBullet(self.bullet_group, self.rect.right, self.rect.top)
            self.bullet_group.add(bullet)
        self.rect.top = self.rect.top - self.speed
        if self.rect.top < -33:
            self.remove()

    def update(self):
        self.auto_move()
        self.auto_fire()
        self.display()

    @classmethod
    def clear_bullets(cls):
        cls.bullets.empty()

#玩家子弹类
class Bullet(pygame.sprite.Sprite):
    def __init__(self, screen, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.speed = 10
        self.image = pygame.image.load("子弹.png")
        self.rect = self.image.get_rect()
        self.rect.topleft = [x + 100/2 - 22/2,y - 33]
        self.screen = screen


    def update(self):
        self.rect.top = self.rect.top - self.speed
        if self.rect.top < -33:
            self.remove()

#敌方子弹类
class EnemyBullet(pygame.sprite.Sprite):
    def __init__(self, group, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("敌方子弹.png")
        self.speed = 10
        self.rect = self.image.get_rect()
        self.rect.topleft = [x + 50/2 - 10/2,y + 20]

        #展示子弹
        self.bullet_group = group

    def auto_move(self):
        self.y += self.speed

    def update(self):
        self.rect.top = self.rect.top + self.speed
        if self.rect.top > 888:
            self.kill()


class Bomb:
    def __init__(self,screen,type):
        self.screen = screen
        if type == "enemy":
            self.mImage = [pygame.image.load("小敌机爆炸" + str(v) + ".png") for v in range(1,5)]
        elif type == "player":
            self.mImage = [pygame.image.load("玩家飞机爆炸" + str(v) + ".png") for v in range(1,5)]

        #循环播放索引
        self.mIndex = 0
        #爆炸设置
        self.mPos = [0,0]
        #是否可见
        self.mVisible = False


    def action(self,rect):
        #爆炸坐标
        self.mPos[0] = rect.left
        self.mPos[1] = rect.top
        #爆炸开关
        self.mVisible = True

    #绘制爆炸
    def draw(self):
        if not self.mVisible:
            return
        self.screen.blit(self.mImage[self.mIndex], (self.mPos[0],self.mPos[1]))
        self.mIndex += 1
        if self.mIndex >= len(self.mImage):
            self.mIndex = 0
            self.mVisible = False


class Background(object):
    #初始化地图
    def __init__(self,screen):
        self.mImage1 = pygame.image.load("飞机大战背景 (2).png")
        self.mImage2 = pygame.image.load("飞机大战背景 (2).png")
        #窗口
        self.screen = screen
        #地图移动
        self.y1 = 0
        self.y2 = -self.mImage1.get_height()

    #地图移动
    def move(self):
        self.y1 +=2
        self.y2 += 2
        if self.y1 >= self.mImage1.get_height():
            self.y1 = 0
        if self.y2 >= self.mImage2.get_height():
            self.y2 = 0

    def draw(self):
        self.screen.blit(self.mImage1, (0,self.y1))
        self.screen.blit(self.mImage2, (0,self.y2))

class Manager:

    create_enemy_id = 10
    pygame.init()
    game_over_id = pygame.USEREVENT + 2
    #游戏是否结束
    is_game_over = False
    #倒计时
    over_time = 3
    game_over_timer = pygame.time.Clock()
    countdown_id = pygame.USEREVENT + 3

    def __init__(self):
        #窗口
        self.screen = pygame.display.set_mode((456,888),0,32)
        #背景
        self.map = Background(self.screen)
        #装玩家精灵的group
        self.players = pygame.sprite.Group()
        #装敌机精灵的group
        self.enemys = pygame.sprite.Group()
        #装载敌机子弹精灵的group
        self.enemy_bullets = pygame.sprite.Group()
        #玩家爆炸的对象
        self.player_bomb = Bomb(self.screen,'player')
        #敌机爆炸的对象
        self.enemy_bomb = Bomb(self.screen,'enemy')


    def exit(self):
        print("退出")
        pygame.quit()
        exit()

    def show_over_text(self):
        bg_height = self.map.mImage1.get_height()
        self.drawtext(f'gameover {Manager.over_time}',100,456,textheight=50,fontcolor=[255,0,0])


    def game_over_timer(self):
        self.show_over_text()
        Manager.over_time -= 1
        if Manager.over_time <= 0:
            pygame.time.set_timer(Manager.game_over_id,0)#计时器停止
            #倒计时重新计算
            Manager.is_game_over = False
            Manager.over_time = 3
            self.start_game()

    def start_game(self):
        #清空
        EnemyPlane.clear_bullets()
        HeroPlane.clear_bullets()
        #重新创建一个manager对象开始游戏
        manager = Manager()
        #执行main方法
        manager.main()

    def new_player(self):
        player = HeroPlane(self.screen)
        self.players.add(player)

    def new_enemy(self):
        bg_height = self.map.mImage1.get_height()
        enemy = EnemyPlane(self.screen,self.enemy_bullets,bg_height)
        self.enemys.add(enemy)

    def drawtext(self,text,x,y,textheight=30,fontcolor=(255,0,0),background=None):
        #从字体文件中提取字体
        font_object = pygame.font.Font('SourceHanSerifSC-Regular.otf',textheight)
        #显示文字
        text_object = font_object.render(text,True,fontcolor,background)
        #获取矩形占位
        text_rect = text_object.get_rect()
        #坐标
        text_rect.topleft = (x,y)
        #绘制
        self.screen.blit(text_object,text_rect)



    def main(self):
        self.new_player()
        pygame.time.set_timer(Manager.create_enemy_id,2000)
        self.enemys.update()
        while True:
            self.map.move()
            # 贴到窗口
            self.map.draw()
            # 绘制文字
            self.drawtext("hp1", 0, 0)
            #游戏结束显示文字
            if Manager.is_game_over:
                self.show_over_text()

            self.enemys.draw(self.screen)
            self.players.draw(self.screen)
            self.enemy_bullets.draw(self.screen)

            for event in pygame.event.get():
            #全部事件
                if event.type == pygame.QUIT:
                    self.exit()#退出

                elif event.type == Manager.create_enemy_id:
                    self.new_enemy()#创建敌机

                elif event.type == Manager.countdown_id:
                    if Manager.is_game_over:#只在结束时启动
                        self.game_over_timer()



            #爆炸对象
            self.player_bomb.draw()
            self.enemy_bomb.draw()
            #判断碰撞爆炸
            iscllide = pygame.sprite.groupcollide(self.players,self.enemys,True,True)#todo 搞清楚这段
            hit_by_bullets = pygame.sprite.groupcollide(self.enemy_bullets,self.players,True,True)
            for player,enemy_list in iscllide.items():
                for enemy in enemy_list:
                    self.player_bomb.action(player.rect)
                    self.enemy_bomb.action(enemy.rect)
                    Manager.is_game_over = True
                    Manager.over_time = 3  # 重置秒数
                    pygame.time.set_timer(Manager.countdown_id, 1000)  # 每秒触发
            for player,bullets in hit_by_bullets.items():
                for bullet in bullets:
                    self.player_bomb.action(player.rect)
                    bullet.kill()
                    Manager.is_game_over = True
                    Manager.over_time = 3  # 重置倒计时
                    pygame.time.set_timer(Manager.countdown_id, 1000)
            for player in self.players:
                is_enemy = pygame.sprite.groupcollide(self.enemys,player.bullets,True,True)
                for bullet,enemy_list in is_enemy.items():
                    for enemy in enemy_list:
                        self.enemy_bomb.action(enemy.rect)
            #玩家飞机和子弹
            self.players.update()
            #敌机
            self.enemys.update()
            #敌机子弹
            self.enemy_bullets.update()
            #刷新内容
            pygame.display.update()
            time.sleep(0.01)
if __name__ == '__main__':
    manager = Manager()
    manager.main()