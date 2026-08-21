#1----->10  //target = 5    stop
for i in range(5):
    if i == 2:
        pass
        print("Pass executed")
    if i == 3:
        continue
    print(i)  #0,1,pass executed , 2,4