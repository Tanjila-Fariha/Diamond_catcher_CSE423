# ===== OpenGL 2D Point Drawing Example =====
# This program displays a single yellow point using PyOpenGL + GLUT.

from OpenGL.GL import *     # Core OpenGL functions (drawing, colors, etc.)
from OpenGL.GLUT import *   # GLUT library (window creation, display, loop)
from OpenGL.GLU import *    # OpenGL Utility Library (projection utilities)
import random
# --- Global coordinates of the point ---
catcher_x, catcher_y = 0,10
WINDOW_WIDTH, WINDOW_HEIGHT = 500,500
pause=False
game_over=False
diamond_x,diamond_y=random.uniform(10.0,490.0),430
diamond_speed=0.2
score=0
d_a=random.uniform(0.4,1.0)
d_b=random.uniform(0.4,1.0)
d_c=random.uniform(0.4,1.0)
cheat_mode=False
c=0.3
# ===== Coordinate Conversion =====
def convert_coordinate(x, y):
    """
    Converts mouse (screen) coordinates to OpenGL (Cartesian) coordinates.
    Top-left of the window is (0,0) in screen space,
    but OpenGL center is (0,0).
    """
    a = x
    b = (WINDOW_HEIGHT) - y
    return a, b

def find_zone(x1,y1,x2,y2):
    if abs(x2-x1)>=abs(y2-y1):
        if (x2-x1)>=0 and y2-y1>=0:
            zone=0
        elif (x2-x1)<0 and (y2-y1)>=0:
            zone=3
        elif (x2-x1)<0 and (y2-y1)<0:
            zone=4
        elif (x2-x1)>=0 and (y2-y1)<0:
            zone=7
    else:
        if (x2-x1)>=0 and y2-y1>=0:
            zone=1
        elif (x2-x1)<0 and (y2-y1)>=0:
            zone=2
        elif (x2-x1)<0 and (y2-y1)<0:
            zone=5
        elif (x2-x1)>=0 and (y2-y1)<0:
            zone=6
    return zone

def convert_to_z0(x1,y1,x2,y2,zone):
    if zone==0:
        return x1,y1,x2,y2
    elif zone==1:
        x1_new=y1
        y1_new=x1
        x2_new=y2
        y2_new=x2
    elif zone==2:
        x1_new=y1
        y1_new=-x1
        x2_new=y2
        y2_new=-x2
    elif zone==3:
        x1_new=-x1
        y1_new=y1
        x2_new=-x2
        y2_new=y2
    elif zone==4:
        x1_new=-x1
        y1_new=-y1
        x2_new=-x2
        y2_new=-y2
    elif zone==5:
        x1_new=-y1
        y1_new=-x1
        x2_new=-y2
        y2_new=-x2
    elif zone==6:
        x1_new=-y1
        y1_new=x1
        x2_new=-y2
        y2_new=x2
    elif zone==7:
        x1_new=x1
        y1_new=-y1
        x2_new=x2
        y2_new=-y2
    return x1_new,y1_new,x2_new,y2_new

def convert_to_original(x,y,zone):
    if zone==0:
        return x,y
    elif zone==1:
        x_actual=y
        y_actual=x

    elif zone==2:
        x_actual=-y
        y_actual=x
 
    elif zone==3:
        x_actual=-x
        y_actual=y

    elif zone==4:
        x_actual=-x
        y_actual=-y
  
    elif zone==5:
        x_actual=-y
        y_actual=-x

    elif zone==6:
        x_actual=y
        y_actual=-x
 
    elif zone==7:
        x_actual=x
        y_actual=-y
    return x_actual,y_actual

# ===== Draw Functions =====
def draw_point(x, y, size=2):
    """Draws a single point at (x, y) with given size."""
    glPointSize(size)
    glBegin(GL_POINTS)
    glVertex2f(x, y)
    glEnd()

def draw_line(x1,y1,x2,y2):
    zone=find_zone(x1,y1,x2,y2)
    x1,y1,x2,y2=convert_to_z0(x1,y1,x2,y2,zone)
    dy=y2-y1
    dx=x2-x1
    d=2*dy-dx
    dE=2*dy
    dNE=2*(dy-dx)
    y=y1
    x=x1
    while x<=x2:

        a=convert_to_original(x,y,zone)
        draw_point(a[0],a[1])
        if d>0:
            d=d+dNE
            y=y+1
        else:
            d=d+dE
        x=x+1
def draw_catcher(x,y):
    draw_line(x,y,x+100,y)
    draw_line(x,y,x+5,0)
    draw_line(x+5,0,x+95,0)
    draw_line(x+95,0,x+100,10)

def draw_diamond(diamond_x,diamond_y):
    draw_line(diamond_x-10,diamond_y+10,diamond_x,diamond_y)
    draw_line(diamond_x-10,diamond_y+10,diamond_x,diamond_y+20)
    draw_line(diamond_x,diamond_y+20,diamond_x+10,diamond_y+10)
    draw_line(diamond_x, diamond_y, diamond_x+10,diamond_y+10)

def has_collided(box1_x,box1_y,box1_width,box1_height,box2_x,box2_y,box2_width,box2_height):
    return box1_x<box2_x+box2_width and box1_x+box1_width>box2_x and box1_y<box2_y+box2_height and box1_y+box1_height>box2_y


def special_key_listener(key, x, y):
    """Handles special keys (arrows, F-keys, etc.)."""
    global catcher_x,catcher_y,pause,cheat_mode
    if cheat_mode==True:
        pass
    else:
        if pause==True:
            pass  
        elif game_over==True:
            pass
        elif key == GLUT_KEY_RIGHT:
            if catcher_x+30>400:
                catcher_x=400
            else:
                catcher_x+=30
        elif key == GLUT_KEY_LEFT:
            if catcher_x-30<0:
                catcher_x=0
            else:
                catcher_x-=30
        glutPostRedisplay()

# ===== Keyboard & Mouse Interaction =====
def keyboard_listener(key, x, y):
    """Handles normal keyboard inputs."""
    global cheat_mode,c,diamond_speed
    if key == b'c':  # Increase size
        cheat_mode=not(cheat_mode)
        if cheat_mode==True:
            c=diamond_speed+0.1
    glutPostRedisplay()


def mouse_listener(button, state, x, y):
    """
    Handles mouse clicks.
    Left-click: Move ball.
    Right-click: Create a new point.
    """
    global pause,score,diamond_speed,diamond_x,diamond_y,d_a,d_b,d_c,cheat_mode,game_over,catcher_x,catcher_y,c

    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        x,y= convert_coordinate(x, y)

        if x>=450 and x<=470 and y>=460 and y<=480:
            print("Goodbye! Score: ",score)
            glutLeaveMainLoop()
        elif x>=240 and x<=260 and y>=460 and y<=480:
            pause=not(pause)
        


        elif x>=30 and x<=50 and y>=460 and y<=480:
            catcher_x, catcher_y = 0,10
            pause=False
            game_over=False
            diamond_x,diamond_y=random.uniform(10.0,490.0),430
            diamond_speed=0.2
            score=0
            d_a=random.uniform(0.5,1.0)
            d_b=random.uniform(0.5,1.0)
            d_c=random.uniform(0.5,1.0)
            cheat_mode=False
            c=0.3
            print("Starting over!")

# ===== Set up 2D coordinate system =====
def setup_projection():
    glViewport(0, 0, 500, 500)     # Define the portion of the window to render to
    glMatrixMode(GL_PROJECTION)    # Switch to the projection matrix
    glLoadIdentity()               # Reset the projection matrix
    glOrtho(0.0, 500, 0.0, 500, 0.0, 1.0)  # Define a 2D orthographic projection
    glMatrixMode(GL_MODELVIEW)     # Switch back to the modelview matrix

def display():
    global pause,catcher_x,catcher_y,diamond_x,diamond_y,d_a,d_b,d_c,diamond_speed,score,game_over,c
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)  # Clear screen and depth buffer
    glLoadIdentity()                                    # Reset transformations
    setup_projection()                                  # Set up coordinate system
    glColor3f(0.1, 0.8, 0.8)                            # Set color (R, G, B) → Yellow
    draw_line(30,470,50,470)                                  # Draw the point
    draw_line(30,470,38,480)
    draw_line(30,470,38,460)
    glColor3f(1.0, 0.0, 0.0)                            # Set color (R, G, B) → Yellow

    draw_line(450,460,470,480)
    draw_line(450,480,470,460)
    glColor3f(1.0, 0.8, 0.1)
    if pause==False:
        draw_line(240,460,240,480)
        draw_line(260,460,260,480)
    else:
        draw_line(240,460,240,480)
        draw_line(240,480,260,470)
        draw_line(240,460,260,470)
    if game_over==True:
        glColor3f(1.0, 0.0, 0.0)
    else:
        glColor3f(1.0, 1.0, 1.0)
    draw_catcher(catcher_x,catcher_y)
    glColor3f(d_a,d_b,d_c)
    draw_diamond(diamond_x,diamond_y)
    # draw_line(0,10,100,10)
    # draw_line(0,10,5,0)
    # draw_line(5,0,95,0)
    # draw_line(95,0,100,10)
    if has_collided(diamond_x-10,diamond_y,20,20,catcher_x,catcher_y,100,10)==True and game_over!=True:
        score+=1
        print("score:",score)
        if diamond_speed<=3:
            diamond_speed+=0.05
            if cheat_mode==True:
                c+=0.05
        diamond_x,diamond_y=random.uniform(10.0,490.0),430
        d_a=random.uniform(0.5,1.0)
        d_b=random.uniform(0.5,1.0)
        d_c=random.uniform(0.5,1.0)

 

    glutSwapBuffers()  
  



def animate():
    global diamond_speed,diamond_y,catcher_x,catcher_y,score,pause,game_over,c,cheat_mode
    if cheat_mode==True:
        if pause==True:
            glutPostRedisplay()
        else:
            if diamond_x<catcher_x:
                catcher_x-=c
            else:
                if catcher_x<=diamond_x and catcher_x+100>diamond_x:
                    pass
                else:
                    catcher_x+=c
            diamond_y=diamond_y-diamond_speed
            if diamond_y<=0 and not game_over:
                game_over=True
                cheat_mode=False
                print("Game over! Score: ",score)
            glutPostRedisplay()


    else:


        if pause==True:
            glutPostRedisplay()
        else:
            diamond_y=diamond_y-diamond_speed
            if diamond_y<=0 and not game_over:
                game_over=True
                print("Game over! Score: ",score)
            glutPostRedisplay()

        


# ===== Main entry point =====
def main():
    glutInit()                               # Initialize GLUT
    glutInitDisplayMode(GLUT_RGBA)           # Set display mode: RGBA color
    glutInitWindowSize(500, 500)             # Set window size (width, height)
    glutInitWindowPosition(0, 0)             # Set window position (top-left corner)
    glutCreateWindow(b"Lab 2")     # Create window with a title
    glutDisplayFunc(display)                 # Register display callback
    glutIdleFunc(animate)
    glutKeyboardFunc(keyboard_listener)
    glutSpecialFunc(special_key_listener)
    glutMouseFunc(mouse_listener)

    glutMainLoop()                          # Start the main event-processing loop
    


# ===== Run the program =====
if __name__ == "__main__":
    main()
