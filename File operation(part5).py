new_file = open('Shaheer.txt', 'x')
new_file.close()

import os 
print("Checking if my file exists or not...")
if os.path.exists('Shaheer.txt'):
    os.remove('Shaheer.txt')
else:
    print("This file does not exist")

my_file = open('Shaheer.txt2', 'w')
my_file.write("Hi! I am penguin and I am 1 year old.")
my_file.close()

os.remove('Codingal.txt')
os.rmdir('Folder')