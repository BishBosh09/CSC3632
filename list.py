import os

path = "/home/student/CSC3632/known-cyber-attacks"

with open('Compile.md','w') as f:
    f.write(str(os.listdir(path)))
    f.close()

