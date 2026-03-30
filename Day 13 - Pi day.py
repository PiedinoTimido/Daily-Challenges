import math #import math
def cut_pie(diameter, friends):
  pi = math.pi #lets get pi
  c = diameter * pi # get the circumference
  return round(c / friends, 2) #and divide

print(cut_pie(12, 5))