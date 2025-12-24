#Made By: Yashika Kumari

import mysql.connector as sql
con=sql.connect(host="localhost",user="root",passwd="root")
cur=con.cursor()

print('''       welcome to 
                    ########################################
                    ##     HOSPITAL MANAGEMENT SYSTEM     ##
                    ########################################''')

                                                                                     #Creating database for the hospital
cur.execute("create database if not exists y_hospital")
cur.execute("use y_hospital")

                                                                                     #Creating a table for doctors
cur.execute("create table if not exists doctors\
    (docid int primary key,\
    name varchar(20),\
    age int,\
    dept varchar(30),\
    phone varchar(20),\
    salary varchar(10),\
    place varchar(30))")

                                                                                     #creating a table for patients
cur.execute("create table if not exists patients\
    (pid int primary key,\
    name varchar(20),\
    age int,\
    place varchar(30),\
    phone varchar(20),\
    doc varchar(20),\
    fees int)")

                                                                                    #creating a table for nurses
cur.execute("create table if not exists nurses\
    (nid int primary key,\
    nurname varchar(20),\
    age int,\
    phone varchar(20),\
    place varchar(30),\
    salary varchar(10))")

                                                                                    #creating a table for workers
cur.execute("create table if not exists workers\
    (wid int primary key,\
    name varchar(20),\
    age int,\
    place varchar(30),\
    phone varchar(20),\
    salary varchar(10))")

                                                        #creating a table for the entries of individuals availing vaccination
cur.execute("create table if not exists vaccination\
    (name varchar(20),\
    age int,\
    aadharno varchar(30),\
    phone varchar(20),\
    gender char(1),\
    dose varchar(30))")
    
while True:
    print('''
        1: Sign up(new patient) in the hospital
        2: ADMIN corner
        3: Vaccination for Covid-19
        4: Staff and patients record
        5: Exit                   ''')

                                                                    #Registering a new patient
    ch=int(input("Enter your choice:"))
    if ch==1:
        n=int(input("Enter ID: "))
        name=input("Enter your name: ")
        age=int(input("Enter your age: "))
        place=input("Enter place: ")
        phone=int(input("Phone number: "))
        doc=input("Enter the doctor to be recommended: ")
        fees=int(input("Enter fees: "))
        cur.execute(f"insert into patients values\
            ({n},\
            '{name}',\
            {age},\
            '{place}',\
            {phone},\
            '{doc}',\
            {fees})")
        con.commit()
        
        print('''    
                ===========================
                    New patient admitted
                ===========================''')
                                                                    #For entry/To edit details
    elif ch==2:
        print("----Choose among followings----")
        print("1: Patient")
        print("2: Doctor")
        print("3: Nurse")
        print("4: Workers")
        print("5: Exit")
        choice=int(input("Enter your choice: "))

        if choice==1:                                                                                     #Options related to patients
            print("1: Discharge")
            print("2: Edit details")
            c=int(input("Enter your choice: "))
            cur.execute("select * from patients")
            for i in cur:
                print(i)
            pid=int(input("Enter patient's ID: "))
            pname=input("Enter patient's name: ")

            if c==1:
                print("Do you really want to discharge (Y/N): ")
                confirm=input()
                if confirm.lower() == "y":                                                                 #Discharging a patient
                    cur.execute(f"delete from patients where pid={pid} and name = '{pname}'")
                    con.commit()
                    print("------Patient is discharged------")
                
            elif c==2:                                                                                    #Modifying details of patients
                while True:
                    print("What do you want to modify?")
                    print("1: Patient's id\n2: Name\n3: age\n4: place\n5: Phone number\n6: Exit")
                    c2=int(input("Enter your choice:"))

                    if c2==1:
                        newpid=int(input("Enter the new ID: "))
                        cur.execute(f"update patients set pid={newpid} where name='{pname}'")
                        con.commit()
                        print("----Updated----")

                    elif c2==2:
                        newname=input("Enter name: ")
                        cur.execute(f"update patients set name='{newname}' where pid={pid} and name='{pname}'")
                        con.commit()
                        print("----Updated----")
                    
                    elif c2==3:
                        newage=int(input("Enter the age: "))
                        cur.execute(f"update patients set age={newage} where pid={pid} and name='{pname}'")
                        con.commit()
                        print("----Updated----")

                    elif c2==4:
                        newplace=input("Enter place: ")
                        cur.execute(f"update patients set place={newplace} where pid={pid} and name='{pname}'")
                        con.commit()
                        print("----Updated----")
                    
                    elif c2==5:
                        newphone=int(input("Enter the phone number: "))
                        cur.execute(f"update patients set phone={newphone} where pid={pid} and name='{pname}'")
                        con.commit()
                        print("----Updated----")
                    
                    
                    elif c2==6:
                        break
                    
                    else:
                        print("Choice invalid")
            
            else:
                print("Choice invalid")
        
        elif choice==2:                                                                                 
            print("1: Entry\n2: Delete\n3: Edit details\n4: Exit")
            c3=int(input("Enter your choice:"))
            if c3==1:                                                             #Entering doctor's details
                id=int(input("Enter ID: "))
                name=input("Enter the name: ")
                age=int(input("Enter the age: "))
                dept=input("Enter department: ")
                phone=int(input("Enter phone number: "))
                sal=float(input("Enter the salary: "))
                place=input("Enter the place: ")
                cur.execute(f"insert into doctors values({id},'{name}',{age},'{dept}',{phone},{sal},'{place}')")
                con.commit()
                print('''
                                    ==========================
                                       Successfully entered
                                    ==========================
                        ''')
            
            elif c3==2:
                cur.execute("select * from doctors")
                for i in cur:                                                      #Deleting a record
                    print(i)
                id=int(input("Enter ID: "))
                name=input("Enter name: ")
                print("Do you really want to delete(Y/N): ")
                confirm=input()
                if confirm.lower() == "y":
                    cur.execute(f"delete from doctors where docid={id} and name='{name}'")
                    print("              --------Successfully deleted------------")
                
                
            elif c3==3:
                cur.execute("select * from doctors")
                for i in cur:                                                       #Modifying a record
                    print(i)
                docid=int(input("Enter the ID: "))
                dname=input("Enter name: ")
                while True:
                    print("What do you want to modify?")
                    print("1: Doctor's id\n2: Name\n3: age\n4: department\n5: Phone number\n6: Salary\n7: Place\n8: Exit")
                    c2=int(input("Enter your choice: "))
                    
                    if c2==1:
                        newpid=int(input("Enter the new ID: "))
                        cur.execute(f"update doctors set docid={newpid} where name='{dname}'")
                        con.commit()
                        print("----Updated----")

                    elif c2==2:
                        newname=input("Enter name: ")
                        cur.execute(f"update doctors set name='{newname}' where docid={docid} and name='{dname}'")
                        con.commit()
                        print("----Updated----")
                    
                    elif c2==3:
                        newage=int(input("Enter the age: "))
                        cur.execute(f"update doctors set age={newage} where docid={docid} and name='{dname}'")
                        con.commit()
                        print("----Updated----")
                    
                    elif c2==4:
                        newdept=input("Enter Department: ")
                        cur.execute(f"update doctors set dept='{newdept}' where docid={docid} and name='{dname}'")
                        con.commit()
                        print("----Updated----")

                    elif c2==5:
                        newphone=int(input("Enter the phone number: "))
                        cur.execute(f"update doctors set phone={newphone} where docid={docid} and name='{dname}'")
                        con.commit()
                        print("----Updated----")

                    elif c2==6:                                            #Various options for modifying salary
                        while True:
                            print("1: Increase by percentage\n2: Decrease by percentage\n3: Increase by value\n4: Decrease by value\n5: Set value\n6: Exit")
                            c4=int(input("Enter your choice: "))
                            if c4==1:
                                x=float(input("Enter percentage: "))
                                cur.execute(f"update doctors set salary=salary+salary*{x}/100 where docid={docid} and name='{dname}'")
                                con.commit()
                                print("----Updated----")
                            elif c4==2:
                                x=float(input("Enter percentage: "))
                                cur.execute(f"update doctors set salary=salary+salary*{x}/100 where docid={docid} and name='{dname}'")
                                con.commit()
                                print("----Updated----")
                            elif c4==3:
                                val=float(input("Enter the value: "))
                                cur.execute(f"update doctors set salary=salary+{val} where docid={docid} and name='{dname}'")
                                con.commit()
                                print("----Updated----")
                            elif c4==4:
                                val=float(input("Enter the value: "))
                                cur.execute(f"update doctors set salary=salary-{val} where docid={docid} and name='{dname}'")
                                con.commit()
                                print("----Updated----")
                            elif c4==5:
                                val=float(input("Enter the value: "))
                                cur.execute(f"update doctors set salary={val} where docid={docid} and name='{dname}'")
                                con.commit()
                                print("----Updated----")
                            elif c4==6:
                                break
                            else:
                                print("Choice invalid")

                    elif c2==7:
                        newplace=input("Enter place: ")
                        cur.execute(f"update doctors set place={newplace} where docid={docid} and name='{dname}'")
                        con.commit()
                        print("----Updated----")
                    
                    elif c2==8:
                        break

                    else:
                        print("Choice invalid")

            
        
        elif choice==3:
            print("1: Entry\n2: Delete\n3: Edit details\n4: Exit")
            c3=int(input("Enter your choice:"))
            if c3==1:
                nid=int(input("Enter ID: "))                                     #Entering nurse's details
                nurname=input("Enter the name: ")
                age=int(input("Enter the age: "))
                phone=int(input("Enter phone number: "))
                place=input("Enter place: ")
                sal=float(input("Enter the salary: "))
                
                cur.execute(f"insert into nurses values({nid},'{nurname}',{age},{phone},'{place}',{sal})")
                con.commit()
                print('''
                                    ==========================
                                       Successfully entered
                                    ==========================
                        ''')
            
            elif c3==2:
                cur.execute("select * from nurses")                                                 
                for i in cur:
                    print(i)
                nid=int(input("Enter ID: "))
                nurname=input("Enter name: ")
                print("Do you really want to delete(Y/N): ")               #Deleting a record
                confirm=input()
                if confirm.lower() == "y":
                    cur.execute(f"delete from nurses where nid={nid} and name='{nurname}'")
                    print("              --------Successfully deleted------------")
                
            elif c3==3:
                cur.execute("select * from nurses")
                for i in cur:
                    print(i)
                nid=int(input("Enter the ID: "))
                nurname=input("Enter name: ")
                while True:
                    print("What do you want to modify?")                             #Modifying a record
                    print("1: Nurse's id\n2: Name\n3: age\n4: Phone number\n5: Place\n6: Salary\n7: Exit")
                    c2=int(input("Enter your choice:"))
                    
                    if c2==1:
                        newnid=int(input("Enter the new ID: "))
                        cur.execute(f"update nurses set nid={newnid} where nurname='{nurname}'")
                        con.commit()
                        print("----Updated----")

                    elif c2==2:
                        newname=input("Enter name: ")
                        cur.execute(f"update nurses set nurname='{newname}' where nid={nid} and nurname='{nurname}'")
                        con.commit()
                        print("----Updated----")
                    
                    elif c2==3:
                        newage=int(input("Enter the age: "))
                        cur.execute(f"update nurses set age={newage} where nid={nid} and nurname='{nurname}'")
                        con.commit()
                        print("----Updated----")

                    elif c2==4:
                        newphone=int(input("Enter the phone number: "))
                        cur.execute(f"update nurses set phone={newphone} where nid={nid} and nurname='{nurname}'")
                        con.commit()
                        print("----Updated----")

                    elif c2==6:
                        while True:
                            print("1: Increase by percentage\n2: Decrease by percentage\n3: Increase by value\n4: Decrease by value\n5: Set value\n6: Exit")
                            c4=int(input("Enter your choice: "))
                            if c4==1:
                                x=float(input("Enter percentage: "))
                                cur.execute(f"update nurses set salary=salary+salary*{x}/100 where nid={nid} and nurname='{nurname}'")
                                con.commit()
                                print("----Updated----")
                            elif c4==2:
                                x=float(input("Enter percentage: "))
                                cur.execute(f"update nurses set salary=salary+salary*{x}/100 where nid={nid} and nurname='{nurname}'")
                                con.commit()
                                print("----Updated----")
                            elif c4==3:
                                val=float(input("Enter the value: "))
                                cur.execute(f"update nurses set salary=salary+{val} where nid={nid} and nurname='{nurname}'")
                                con.commit()
                                print("----Updated----")
                            elif c4==4:
                                val=float(input("Enter the value: "))
                                cur.execute(f"update nurses set salary=salary-{val} where nid={nid} and nurname='{nurname}'")
                                con.commit()
                                print("----Updated----")
                            elif c4==5:
                                val=float(input("Enter the value: "))
                                cur.execute(f"update nurses set salary={val} where nid={nid} and nurname='{nurname}'")
                                con.commit()
                                print("----Updated----")
                            elif c4==6:
                                break
                            else:
                                print("Choice invalid")

                    elif c2==5:
                        newplace=input("Enter place: ")
                        cur.execute(f"update nurses set place={newplace} where nid={nid} and nurname='{nurname}'")
                        con.commit()
                        print("----Updated----")
                    
                    elif c2==7:
                        break

                    else:
                        print("Choice invalid")
            

        elif choice==4:
            print("1: Entry\n2: Delete\n3: Edit details\n4: Exit")
            c3=int(input("Enter your choice: "))
            if c3==1:
                wid=int(input("Enter ID: "))                                        #Entering a worker's details
                name=input("Enter the name: ")
                age=int(input("Enter the age: "))
                phone=int(input("Enter phone number: "))
                place=input("Enter place: ")
                sal=float(input("Enter the salary: "))
                
                cur.execute(f"insert into workers values({wid},'{name}',{age},{phone},'{place}',{sal})")
                con.commit()
                print('''
                                    ==========================
                                       Successfully entered
                                    ==========================
                        ''')
            
            elif c3==2:
                cur.execute("select * from workers")
                for i in cur:
                    print(i)
                wid=int(input("Enter ID: "))
                name=input("Enter name: ")
                print("Do you really want to delete (Y/N): ")                          #Deleting a record
                confirm=input()
                if confirm.lower() == "y": 
                    cur.execute(f"delete from workers where wid={wid} and name='{name}'")
                    print("              --------Successfully deleted------------")
                

            elif c3==3:
                print("What do you want to modify?")                                   #Modifying a record
                print("1: Worker's id\n2: Name\n3: age\n4: Phone number\n5: Place\n6: Salary\n7: Exit")
                c2=int(input("Enter your choice: "))
                cur.execute("select * from workers")
                for i in cur:
                    print(i)
                wid=int(input("Enter the ID: "))
                name=input("Enter name: ")

                if c2==1:
                    newnid=int(input("Enter the new ID: "))
                    cur.execute(f"update workers set wid={newnid} where name='{name}'")
                    con.commit()
                    print("----Updated----")

                elif c2==2:
                    newname=input("Enter name: ")
                    cur.execute(f"update workers set name='{newname}' where wid={wid} and name='{name}'")
                    con.commit()
                    print("----Updated----")
                
                elif c2==3:
                    newage=int(input("Enter the age: "))
                    cur.execute(f"update workers set age={newage} where wid={wid} and name='{name}'")
                    con.commit()
                    print("----Updated----")

                elif c2==4:
                    newphone=int(input("Enter the phone number: "))
                    cur.execute(f"update workers set phone={newphone} where wid={wid} and name='{name}'")
                    con.commit()
                    print("----Updated----")

                elif c2==6:
                    while True:
                        print("1: Increase by percentage\n2: Decrease by percentage\n3: Increase by value\n4: Decrease by value\n5: Set value\n6: Exit")
                        c4=int(input("Enter your choice: "))
                        if c4==1:
                            x=float(input("Enter percentage: "))
                            cur.execute(f"update workers set salary=salary+salary*{x}/100 where wid={wid} and name='{name}'")
                            con.commit()
                            print("----Updated----")
                        elif c4==2:
                            x=float(input("Enter percentage: "))
                            cur.execute(f"update workers set salary=salary+salary*{x}/100 where wid={wid} and name='{name}'")
                            con.commit()
                            print("----Updated----")
                        elif c4==3:
                            val=float(input("Enter the value: "))
                            cur.execute(f"update workers set salary=salary+{val} where wid={wid} and name='{name}'")
                            con.commit()
                            print("----Updated----")
                        elif c4==4:
                            val=float(input("Enter the value: "))
                            cur.execute(f"update workers set salary=salary-{val} where wid={wid} and name='{name}'")
                            con.commit()
                            print("----Updated----")
                        elif c4==5:
                            val=float(input("Enter the value: "))
                            cur.execute(f"update workers set salary={val} where wid={wid} and name='{name}'")
                            con.commit()
                            print("----Updated----")
                        elif c4==6:
                            break
                        else:
                            print("Choice invalid")

                elif c2==5:
                    newplace=input("Enter place: ")
                    cur.execute(f"update workers set place={newplace} where wid={wid} and name='{name}'")
                    con.commit()
                    print("----Updated----")
                
                elif c2==7:
                    break

                else:
                    print("Choice invalid")
            
           
        
       

    elif ch==3:                                                         #Booking a slot for vaccination
        print("----Book a slot for vaccination----")
        name=input("Enter your name: ")                                 #Entering of details
        age=int(input("Enter your age: "))
        aadhar=int(input("Enter Aadhar number (without spaces): "))
        phone=int(input("Enter phone number: "))
        gender= input("Enter gender(M/F): ")
        dose=input("Enter the dose: ")
        cur.execute(f"insert into vaccination values('{name}',{age},'{aadhar}',{phone},'{gender}','{dose}')")
        con.commit()
        print("-------Booked successfully-------")
        from datetime import date
        from datetime import timedelta
        today=date.today()
        vacdate=today + timedelta(days=2)
        print("Vaccination date: ",vacdate,"\nTime: 11:00am to 3:00pm")

    elif ch==4:                                   #Displaying all details of all the staff, patients, people who bookes for vaccination
        print("1: Patients\n2: Doctors\n3: Nurses\n4: Workers\n5: Vaccination\n6: Exit")
        choic=int(input("Enter your choice:"))
        if choic==1:
            cur.execute("select * from patients")
            print("Details in the order: Id, Name, Age, Place, Phone number, Doctor assigned, Fess")
            for i in cur:
                print(i)
            
        elif choic==2:
            cur.execute("select * from doctors")
            print("Details in the order: Id, Name, Age, department, Phone number, salary, Place")
            for i in cur:
                print(i)
        elif choic==3:
            cur.execute("select * from nurses")
            print("Details in the order: Id, Name, Age, Phone number, Place, Salary")
            for i in cur:
                print(i)
        elif choic==4:
            cur.execute("select * from workers")
            print("Details in the order: Id, Name, Age, Place, Phone number, Salary")
            for i in cur:
                print(i)
        elif choic==5:
            cur.execute("select * from vaccination")
            print("Details in the order: Name, Age, Aadhar number, Phone number, Gender(M/F), Dose")
            for i in cur:
                print(i)
        elif choic==6:
            break
        else:
            print("Choice invalid")
    elif ch==5:
        print("Thank you")
        break
    else:
        print("Choice invalid")
