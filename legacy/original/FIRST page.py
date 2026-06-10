from sys import exit 
import mysql.connector as sql
conn=sql.connect(host='localhost',user='root',passwd='',database='project')
if conn.is_connected():
  print('successfully connected')
c1=conn.cursor()
print('---------------------------------------------')
print("HOSPITAL MANAGEMENT SYSTEM")
print('---------------------------------------------')
print('"GOD WISHES YOU"')
print("1.LOGIN")
print("2.EXIT")
choice=int(input("ENTER YOUR CHOICE:"))
