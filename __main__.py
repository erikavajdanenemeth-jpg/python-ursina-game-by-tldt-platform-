from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController as fpc





window.title = "TLDT MyGUI-My3D"

app = Ursina(title = "TLDT MyGUI-My3D")



        

cube = Entity(model='cube',scale=4,position=(0,0,0),color=color.black,collider='box')
player = fpc()
wspeed = 10
rspeed = 20

def update():
    
    if held_keys['shift']:
        player.speed = rspeed
    else:
        player.speed = wspeed
    if player.y < vheight:
        player.position = rpoint
        player.velocity = Vec3(0,0,0)
    
ground = Entity(model='plane',collider='box',scale=1000,texture='assets/wood.png',position=(0,-2,0))
tc = Text(parent=cube,world_scale=10,position=(0,0,-0.51),text='The test',color=color.white)

def testing():
    print("It Worked!!!")

chill = Audio('assets/chill.mp3',autoplay=False)
def input(key):
    if key == 'p':
        chill.play()
avatar = Entity(model='assets/avatar.obj',scale=0.020,parent=player,position=(0,0.80),texture='assets/glass.jpg',)

camera.fov = 132

hp = Text(text='HP: 10', x=-.75, y=.45,scale=1.5,font='assets/brush.otf',color=color.red)

btn = Button(text='Testing',texture='assets/btn.png',x=-.75, y=.32,font='assets/brush.otf',scale=0.010,parent=cube,position=(0,0,-0.51),rotate=0.180)

crossx = Text(text='+',scale=1.5,position=(-0.02,0.02),font='assets/brush.otf',color=color.pink)



rpoint = Vec3(0,2,0)
vheight = -15
app.run()
