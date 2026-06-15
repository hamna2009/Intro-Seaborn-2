import pandas
import matplotlib.pyplot as mat
import seaborn

#1
ds =  pandas.read_csv("Tips Dataset.csv")
print(ds.head(10))

#2
seaborn.displot(ds.total_bill, color="black", kde=True) #3
mat.show()
seaborn.displot(ds.tip, color="blue", kde=False)
mat.show()
seaborn.pairplot(ds[["total_bill", "tip", "size"]])
mat.show()

#4
seaborn.jointplot(x="total_bill", y="tip", data=ds, hue="time")
mat.show()

#5
seaborn.pairplot(data=ds, hue="gender")
mat.show()

