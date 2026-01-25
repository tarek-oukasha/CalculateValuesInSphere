def area_of_rectangle(length,breadth):
    area = length*breadth
    return area

def perimeter_of_rectangle(length,breadth):
    perimeter = length*2+breadth*2
    return perimeter

length = int(input("what is the length of the room that you would like to renovate"))
breadth = int(input("what is the breadth of the room that you would like to renovate"))

area =area_of_rectangle(length,breadth)
print(area)


perimeter =perimeter_of_rectangle(length,breadth)
print(perimeter)
