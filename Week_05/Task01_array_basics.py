import numpy as np
scores_list = np.array([ 65 , 75 , 85 , 95 ])
print(scores_list + 5)

score=[ 65 , 75 , 85 , 95 ]
print(score[0] + 5)

print(type(score))
print(type(scores_list))
print(scores_list.shape)
print(scores_list.ndim)
print(scores_list.size)
print(scores_list.dtype)

zero_num = np.zeros(5)
Ones_num = np.ones(5)
Even_num = np.arange(2,11,2)
Linspace_num =np.linspace(0,1,5)
print(zero_num, Ones_num, Even_num, Linspace_num, sep="\n")
