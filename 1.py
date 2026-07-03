import pygame as pg
pg.init()

screen = pg.display.set_mode((800,800))
clock = pg.time.Clock()

class Map():
    def __init__(self):
        self.scheme = [
    "111111",
    "100101",
    "110101",
    "100001",
    "101011",
    "111111"]
        self.tile_size = 50

        self.walls = []
        for y in range(len(self.scheme)):
            for x in range(len(self.scheme[y])):
                if self.scheme[y][x] == "1":
                    self.walls.append(pg.Rect(x*self.tile_size,y*self.tile_size,self.tile_size,self.tile_size))

map = Map()
print(map.walls)

class Player():
    def __init__(self,x,y,speed, turn_speed):
        self.pos = pg.Vector2(x,y)
        self.speed = speed
        self.turn_speed = turn_speed
        self.velocity = pg.Vector2()
        self.direction = 0
        self.collide_radius = 10
        self.rect = pg.Rect(0,0,self.collide_radius*2,self.collide_radius*2)
        self.rect.center = self.pos

        self.rays = []
    


    def controls(self):
        if pg.key.get_pressed()[pg.K_UP]:
            self.velocity.from_polar((self.speed, self.direction))
            

            for w in map.walls:
                if w.colliderect(self.rect.move(round(self.velocity.x), 0)):
                    self.velocity.x = 0
                    print(f"wall collided: {w}")
                if w.colliderect(self.rect.move(0,round(self.velocity.y))):
                    self.velocity.y = 0
                    print(f"wall collided: {w}")
                    
            print(f'''
X{self.rect}\n{self.velocity.x}\n{self.rect.move(round(self.velocity.x+0.5), 0)}''')
            print(f'''
Y{self.rect}\n{self.velocity.y}\n{self.rect.move(0,round(self.velocity.y+0.5))}''')

            self.rect.topleft += self.velocity
            self.pos.update(self.rect.center)            

        elif pg.key.get_pressed()[pg.K_DOWN]:
            self.velocity.from_polar((-self.speed, self.direction))


            for w in map.walls:
                if w.colliderect(self.rect.move(round(self.velocity.x), 0)):
                    self.velocity.x = 0
                    print(f"wall collided: {w}")
                if w.colliderect(self.rect.move(0,round(self.velocity.y))):
                    self.velocity.y = 0
                    print(f"wall collided: {w}")

            print(f'''
X{self.rect}\n{self.velocity.x}\n{self.rect.move(round(self.velocity.x), 0)}''')
            print(f'''
Y{self.rect}\n{self.velocity.y}\n{self.rect.move(0,round(self.velocity.y))}''')

            self.rect.topleft += self.velocity
            self.pos.update(self.rect.center)            

        elif self.velocity != pg.Vector2():
            self.velocity.update(0,0)

        

        
        if pg.key.get_pressed()[pg.K_LEFT]:
            self.direction = (self.direction - self.turn_speed) % 360
            for ray in self.rays:
                ray.rotate_ip(-self.turn_speed)
            
        if pg.key.get_pressed()[pg.K_RIGHT]:
            self.direction = (self.direction + self.turn_speed) % 360
            for ray in self.rays:
                ray.rotate_ip(self.turn_speed)
    

    def build_rays(self,amount_of_rays,fov,lenght):
        angle_per_ray = fov/amount_of_rays

        for ray in range(amount_of_rays):
            self.rays.append(pg.Vector2.from_polar((lenght, self.direction-(fov/2)+ray*angle_per_ray)))


class Minimap():
    def __init__(self,player):
        self.player = player
        self.render_rays = True

        x1, y1 = 0, 0
        for y in range(len(map.scheme)):
            y1 += map.tile_size
        for x in range(len(map.scheme[0])):
            x1 += map.tile_size

        self.surface = pg.Surface((x1,y1))

    def draw(self):
        self.surface.fill("dark green")
        for y in range(len(map.scheme)):
            for x in range(len(map.scheme[y])):
                if map.scheme[y][x] == "1":
                    pg.draw.rect(self.surface,(255,255,255),(x*map.tile_size, y*map.tile_size, map.tile_size, map.tile_size))
        
        pg.draw.circle(self.surface,(255,0,0),(player.pos.x, player.pos.y), 10)
        
        if self.render_rays:
            for ray in player.rays:
                pg.draw.line(self.surface,"red",player.pos,(player.pos + ray))

        screen.blit(self.surface, (0,0))



player = Player(1+map.tile_size*1.5,1+map.tile_size*1.5,3,5)
player.build_rays(10,90,100)
minimap = Minimap(player)


run = True
while run:
    clock.tick(20)
    for e in pg.event.get():
        if e.type == pg.QUIT:
            pg.quit()
    
    player.controls()
    
    minimap.draw()

    
    pg.display.flip()


# maybe should optimize player.direction and player.direction_vector by keeping only vector
# right now its a little over complicated