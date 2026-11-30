#===student management menu===
while True:
    print("1,add student")
    print("2,show all student")
    print("3,show toper")
    print("4,show class statistics")
    print("5,sort student by marks")
    print("6,search students by marks")
    print("7,Exit")
    c = int(input("enter your choice"))
    if c==1:
      n1=str(input("enter your name :"))
      n2=int(input("enter your age :"))
      n3=int(input("enter maths marks :"))
      n4=int(input("enter science marks :"))
      n5=int(input("enter english marks :"))
      n6=int(input("enter history marks :"))
      n7=int(input("enter it skill marks :"))

      total=n3+n4+n5+n6+n7
      avg=total/5
      print(f"total marks of {n1} = {total}")
      print(f"avgavg marks of {n1} = {avg}")
    if avg>=90:
       print(f"student {n1} Got Grade = A")
    if avg>=75:
       print(f"student {n1} Got Grade = B")
    if avg>=50:
       print(f"student {n1} Got Grade = C")
    else :
          print(f"belove 50 = student is fail")
          
    
