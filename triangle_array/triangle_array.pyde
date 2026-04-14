def setup():
    size(500, 500)
    background(255)
    frameRate(2)

def draw():
    
    for i in range(-28, width, 55):
        #for target_variable in range(start, stop, step)
        for j in range(-15, height, 55):
            fill(random(255))
            triangle(i+30, j+75, i+58, j+20, i+86, j+75)
            triangle(i+75, j+30, i+20, j+58, i+85, j+86)
