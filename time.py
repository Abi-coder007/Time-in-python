import time


my_time = int(input("Enter the time: "))

for i in range(my_time,0,-1):
    seconds = i%60
    minitue = int(i/60)%60
    hour = int(i/3600)
    print(f"{hour:02}:{minitue:02}:{seconds:02}")
    time.sleep(1)
print("TIME'S UP ")

'''
o/p
Enter the time: 3603
01:00:03
01:00:02
01:00:01
01:00:00
00:59:59
00:59:58
00:59:57
00:59:56
00:59:55
00:59:54
00:59:53
00:59:52
00:59:51
...
...
...
...
...


'''