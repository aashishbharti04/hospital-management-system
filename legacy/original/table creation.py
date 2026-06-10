import mysql.connector as sql
conn=sql.connect(host='localhost',user='root',passwd='',database='pro1')
if conn.is_connected():
      print('successfully connected')
c1=conn.cursor()
#c1.execute('create table patient_details(p_name varchar(25) primary key,p_age int(3),p_problems varchar(40),p_phono int(15))')
#print('table created')
if choice==1:
  p_name=input('Enter Patient Name:')
  p_age=int(input('Enter Age:'))
  p_problems=input('Enter the Problem/Disease:')
  p_phono=int(input('Enter Phone number:'))
  sql_insert="insert into patient_details values(""'"+p_name+"',"+str(p_age)+",'"+p_problems+"',"+str(p_phono)+")"
  c1.execute(sql_insert)
  print('SUCCESSFULLY REGISTERED')
  conn.commit()
      
#c1.execute('create table doctor_details(d_name varchar(25) primary key,d_age int(3),d_department varchar(40),d_phono int(15))')
#print('table created')  

if choice==2:
  d_name=input('Enter Doctor Name:')
  d_age=int(input('Enter Age:'))
  d_department=input('Enter the Department:')
  d_phono=int(input('Enter Phone number:'))
  sql_insert="insert into doctor_details values(""'"+d_name+"',"+str(d_age)+",'"+d_department+"',"+str(d_phono)+")"
  c1.execute(sql_insert)
  print('ok')
  conn.commit()
#c1.execute('create table worker_details(w_name varchar(25) primary key,w_age int(3),w_workname varchar(40),w_phono int(15))')
#print('table created')           
if choice==3:
  w_name=input('Enter Worker Name:')
  w_age=int(input('Enter Age:'))
  w_workname=input('Enter type of work:')
  w_phono=int(input('Enter Phone number:'))
  sql_insert="insert into worker_details values(""'"+w_name+"',"+str(w_age)+",'"+w_workname+"',"+str(w_phono)+")"
  c1.execute(sql_insert)
  print('ok')
  conn.commit()                  
