import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt

#loading dataset
dt = pd.read_csv('DataSet/library_data.csv')

#Dataset Overview
print("\t------ Library Management Data Analysis ------\t\n")
print("OVERVIEW OF DATASET:\n", dt.head())
print("\nDataSet Shape:\n", dt.shape)
print("\nData Types:\n", dt.dtypes)
print("\nBasic Statistics:\n", dt.describe())

#Data cleaning
print("\nDATA CLEANING:-\n")

#Checking for duplicate values
print("Checking for Duplicate values:-\n", dt.duplicated().sum())
if dt.duplicated().sum() > 0:
    print("Removing Duplicates...\n", dt.drop_duplicates(inplace= True))
    print("values after handling:\n", dt.duplicated().sum())
else:
    print("No Duplicate Values found.")

#Checking for missing values
print("\nChecking for missing values:\n", dt.isnull().sum())
other_missing = dt.drop(columns=["Return_Date"]).isnull().sum().sum()
if other_missing > 0:
    print("Missing Value found in Columns Other than Return_Date.\n")
    print("Removing Affected Rows..\n")
    dt = dt[dt.drop(columns=["Return_Date"]).notnull().all(axis = 1)]
    print("Row Removed Successfully.\n")
else:
    print("\nNo Null value found..\n")

#For Return Dates
unreturned_books = dt[dt["Return_Date"].isnull()]
if len(unreturned_books) > 0:
    print("Total Unreturned Books:\n", len(unreturned_books))
else:
    print("All Books have been returned.\n")

#Date Conversion
dt["Issue_Date"] = pd.to_datetime(dt["Issue_Date"])
dt["Return_Date"] = pd.to_datetime(dt["Return_Date"])

#Feature Engineering
#Borrow Duration
dt["Borrow_Days"] = (dt["Return_Date"] - dt["Issue_Date"]).dt.days
#Issue Month
dt["Issue_Month"] = (dt["Issue_Date"].dt.month_name())

 #Data Analysis
print("\nDATA ANALYSIS:-\n")
print("Most Borrowed Books (Top 5):\n", dt["Book_Title"].value_counts().head())
print("\nMost Active Student (Top 5):\n", dt["Student_Name"].value_counts().head())
print("\nMost Popular Genres (First 3):\n", dt["Genre"].value_counts().head(3))
print("\nAvg Borrow Duration:\n", dt["Borrow_Days"].mean())
print("\nLongest Borrow Duration:\n", dt["Borrow_Days"].max())
print("\nMonthly Borrowing Trends:\n",dt["Issue_Month"].value_counts())

#Visualizatoin
#Top Borrowed Books
tpbooks = dt["Book_Title"].value_counts().head(5)
tpbooks.plot(kind = "bar", color ="skyblue", edgecolor = "black")
plt.title("Most Borrowed Books")
plt.xlabel("Titles")
plt.ylabel("Count")
plt.show()

#Returned vs unreturned books
status = dt["Status"].value_counts()
plt.pie(status, labels=status.index, autopct="%1.1f%%",wedgeprops={"width": 0.6})
plt.title("Book Return Status")
plt.show()

#Top most Active students
tpstudent = dt["Student_Name"].value_counts().head(8)
tpstudent.plot(kind = "bar", color ="pink", edgecolor = "black")
plt.title("Most Active Students")
plt.xlabel("Students Name")
plt.ylabel("number of Book Borrowed")
plt.show()

#Popular Genre
genre = dt["Genre"].value_counts()
plt.figure(figsize=(8,8))
plt.pie(genre,labels=genre.index,autopct="%1.1f%%",
        startangle=90, wedgeprops={"width": 0.3})
plt.title("Popluar Genre")
plt.show()

#Book Distribution
title = dt["Book_Title"].value_counts().head(10)
title.plot(kind="bar", color="skyblue", edgecolor="black" )
plt.title("Book Titles")
plt.xlabel("Titles")
plt.ylabel("Numbers")
plt.show()

#Borrow Distribution
days = dt["Borrow_Days"]
title.plot(kind="hist",color="pink", edgecolor= "black")
plt.title("Borrow Duration Distribution")
plt.xlabel("Days")
plt.ylabel("Frrequency")
plt.show()

