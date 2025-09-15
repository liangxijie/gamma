#! python3
#coding=utf-8

import matplotlib.pyplot as plt
import numpy as np
import math

#修改本变量可以更改点数，如16、32、64等
POINT_NUM = 32

#指数曲线最大为2的MAX_POWER次方
MAX_POWER = 9

# POINT_NUM 个点
x1 = np.linspace(0,MAX_POWER,POINT_NUM)

#f = 2^(x)
up =[]
for i in x1:
    temp = round(2**i)
    #得到升序列
    up.append( temp )

x2 = np.linspace(MAX_POWER,2*MAX_POWER,POINT_NUM)

#f = 2^(2*MAX_POWER-x)
down=[]
for i in x2:
    temp = round(2**(MAX_POWER*2-i))

    #得到降序列
    down.append( temp )

line = list(x1)+list(x2)
val = list(up)+list(down)

print(line)
print("*"*80)
print(list(map(int,val)))

#写入序列到文件
#with open("py_index_Wave.c",'w',encoding= 'gb2312') as f:
#    print(list(map(int,val)),file= f)

#绘图
plt.plot(line,val,"-o")
plt.show()
