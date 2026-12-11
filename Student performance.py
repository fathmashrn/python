#Student Performance Analysis 

import pandas as pd
import matplotlib.pyplot as plt

data={
    "name":["anu","minu","arul","laya","aydi"],
    "maths":[67,89,78,69,94],
    "sci":[98,97,96,89,87],
    "com":[67,89,50,78,90],
    "attendance":[90,89,92,79,80]
}
df=pd.DataFrame(data)
print(df)

df["average"]=df[["maths","sci","com"]].mean(axis=1)
print(df[["name","average"]])

topper=df.loc[df["average"].idxmax()]
print("Highest Mark: ")
print(topper["name"])

df[["maths","sci","com"]].mean().plot(kind="bar")
plt.show()

def grade(marks):
  if marks>=90:
    return "A"
  elif marks>=80:
    return "B"
  elif marks>=70:
    return "C"
  elif marks>=60:
    return "D"
  else:
    return "E"

df["grade"]=df["average"].apply(grade)
print(df)
df["grade"].value_counts().plot(kind="pie",autopct="%1.1f%%")
plt.show()

plt.plot(["maths","sci","com"],df.loc[0,["maths","sci","com"]],marker="o")
plt.show()

plt.hist(df["average"],bins=5)
plt.show()

plt.scatter(df["attendance"],df["average"])
plt.show()
