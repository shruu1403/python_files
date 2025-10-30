import pandas as pd
# list=[1,2,3,4,5]
# data=pd.Series(list)
# print(data)
import numpy as np

# Student = {
#     "id1":"shruti",
#     "id2":"sweta",
#     "id3":0,
#     "id4":True
# }
# print(Student)

id=np.array(["id1","id2","id3","id4"])
Student=np.array(["shruti","sweta","tisha","bhawna"])
Student_table=pd.Series(Student,index=id)
print(Student_table)


