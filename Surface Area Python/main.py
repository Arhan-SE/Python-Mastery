from formulas import cube, cone

num = int(input("What is the length of the side of your cube: "))

cube = cube(num)

print(f"CSA: {cube.csa_cube()}")
print(f"TSA: {cube.tsa_cube()}")
print(f"Volume: {cube.volume_cube()}")
print()

raduis = int(input("What is the raduis of the cone: "))
slant_hight = int(input("What is the slant hieght of the cone: "))
hieght = int(input("What is the slant hieght of the cone: "))

cone = cone(raduis, slant_hight, hieght)
print(f"CSA: {cone.csa_cone()}")
