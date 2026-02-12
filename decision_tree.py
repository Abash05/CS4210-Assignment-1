#-------------------------------------------------------------------------
# AUTHOR: Ahmad Sawalha
# FILENAME: decision_tree.py
# SPECIFICATION: a program to build a decision tree and visualize it
# FOR: CS 4210- Assignment #1
# TIME SPENT: 3 hours
#-----------------------------------------------------------*/

#IMPORTANT NOTE: DO NOT USE ANY ADVANCED PYTHON LIBRARY TO COMPLETE THIS CODE SUCH AS numpy OR pandas. You have to work here only with standard
# dictionaries, lists, and arrays

#importing some Python libraries
import os
from sklearn import tree
import matplotlib.pyplot as plt
import csv
db = []
X = []
Y = []

#reading the data in a csv file
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, 'contact_lens.csv')

with open(file_path, 'r') as csvfile:
  reader = csv.reader(csvfile)
  for i, row in enumerate(reader):
      if i > 0: #skipping the header
         db.append (row)

#encode the original categorical training features into numbers and add to the 4D array X.
for row in db:
    if row[0] == 'Young':
        age = 1
    elif row[0] == 'Prepresbyopic':
        age = 2
    else:
        age = 3

    if row[1] == 'Myope':
        spectacle = 1
    else:
        spectacle = 2

    if row[2] == 'Yes':
        astigmatism = 1
    else:
        astigmatism = 2

    if row[3] == 'Reduced':
        tear = 1
    else:
        tear = 2

    X.append([age, spectacle, astigmatism, tear])

#encode the original categorical training classes into numbers and add to the vector Y.
Y = []
for row in db:
    if row[4] == 'Yes':
        Y.append(1)
    else:
        Y.append(0)   

#fitting the depth-2 decision tree to the data using entropy as your impurity measure
clf = tree.DecisionTreeClassifier(criterion='entropy', max_depth=2)
clf = clf.fit(X, Y)

#plotting decision tree
tree.plot_tree(clf, feature_names=['Age', 'Spectacle', 'Astigmatism', 'Tear'], class_names=['No','Yes'], filled=True, rounded=True)
plt.show()