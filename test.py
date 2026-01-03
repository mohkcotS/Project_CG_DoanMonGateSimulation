import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import math

# --- 1. Helper Function to Draw a Circle ---
def draw_circle(x, y, radius, color):
    """
    Draws a circle at (x,y) with a specific radius and color.
    """
    glColor3f(*color) # Unpack tuple (r, g, b)
    
    glBegin(GL_LINE_LOOP)
    # Approximate a circle with 100 segments
    segments = 100
    for i in range(segments):
        theta = 2.0 * math.pi * i / segments
        dx = radius * math.cos(theta)
        dy = radius * math.sin(theta)
        glVertex2f(x + dx, y + dy)
    glEnd()

# --- 2. Input Handling ---
def get_user_input():
    print("--- Gloriole Animation Settings ---")
    try:
        n = int(input("Enter number of circles (n): "))
        r = float(input("Enter radius increment (r): "))
        cx = float(input("Enter center X (e.g., 400): "))
        cy = float(input("Enter center Y (e.g., 300): "))
        return n, r, cx, cy
    except ValueError:
        print("Invalid input. Using defaults: n=10, r=20, center=(400,300)")
        return 10, 20.0, 400.0, 300.0

# --- 3. Main Function ---
def main():
    # Get inputs
    n, r_step, cx, cy = get_user_input()

    # Initialize Pygame
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Gloriole Animation - Press ANY KEY to Exit")

    # Setup OpenGL Orthographic projection (2D)
    gluOrtho2D(0, 800, 600, 0) # Top-left is (0,0), similar to screen coords

    # Colors
    COLOR_BG = (0.0, 0.0, 0.0)      # Black
    COLOR_GLORIOLE = (1.0, 0.8, 0.0) # Gold/Yellow

    # Clear screen initially
    glClearColor(0, 0, 0, 1) 
    glClear(GL_COLOR_BUFFER_BIT)
    
    running = True
    clock = pygame.time.Clock()

    while running:
        # --- PHASE 1: Draw n circles (Inside -> Outside) ---
        for i in range(1, n + 1):
            # Check for exit request strictly inside the loop
            for event in pygame.event.get():
                if event.type == QUIT or event.type == KEYDOWN:
                    running = False
                    break
            if not running: break

            current_radius = i * r_step
            
            # Draw the circle
            draw_circle(cx, cy, current_radius, COLOR_GLORIOLE)
            
            # Update display
            pygame.display.flip()
            pygame.time.wait(50) # Small delay to see animation

        if not running: break

        # --- PHASE 2: Delete circles (Outside -> Inside) ---
        # "Delete by redrawing using background color"
        for i in range(n, 0, -1):
            # Check for exit request
            for event in pygame.event.get():
                if event.type == QUIT or event.type == KEYDOWN:
                    running = False
                    break
            if not running: break

            current_radius = i * r_step

            # Draw over existing circle with Background Color
            draw_circle(cx, cy, current_radius, COLOR_BG)
            
            # Update display
            pygame.display.flip()
            pygame.time.wait(50) # Small delay to see animation

    pygame.quit()

if __name__ == "__main__":
    main()