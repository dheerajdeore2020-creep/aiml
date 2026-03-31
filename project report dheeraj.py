import pandas as pd

print("" , ›•  ›• ,"" , ›•  •,›"" , ›•  , • ›" •›, "  •›, " •› ,"  " • ›," , ›•  " ›•, , • ›"" , ›•  , ›• "" , ›•  ›•,"" , ›•  •" › ,
•›, "  • › ",› , •"•› ",  ")
print("	Bus Reservation System	")
print("" •›,  •›,"  •›, ""•› ,  ›,•"" , ›•  • ,› "•› ",  •›, ""•› ,  ,• ›"" , ›•  "›• ," , ›•  ›•,"" , ›•  " ›•,•,› "  •› ",
 , ›• "•›, "  • › ," •› ,"  ") print()


m=input("PRESS ENTER TO Continue	")


def menu(): print()
print(" 1.Know about the Project	") print(" 2.Reading file bus	")
print(" 3.Adding New Detail	")
 
print(" 4.Schedule of All Buses ") print(" 5.Sorting of buses")
print(" 6.Bus Enquiry") print(" 7.Cancel Bus")
print(" 8.Ticket Reservation")
print(" 9.Adding New Passnger Tickects Detail") print(" 10.Total Sale of Tickets")
print("  11.Exit++++")  print()

print("¨=I-"?ˆ □"=□¨-" ?ˆI-□¨" ?ˆ=II□¨- ?=ˆ"" =□¨-"?ˆ"I"I□"-=ˆ ?¨=□¨-" ?Iˆ?I=□¨ˆ "-=□¨- ?ˆ""II=□" ?ˆ¨- =□¨-"?ˆ"I¨-□= ?ˆ""I=□¨- ?ˆ""I¨I=□" ?ˆ-"=□¨- ?ˆ"II=□¨" ?ˆ-ˆ? "¨□=I--¨□= ?ˆ""I-="¨" ?ˆ□I
=□¨-" ?ˆ"I=□¨- ?ˆ""I-=□¨" ?ˆ"I -=□¨"ˆ?I"ˆ? "-¨□=I")





menu()
def about():
print("Embark on a journey of innovation and efficiency with our
cutting-edge Bus Reservation System project. In the fast-paced world of travel, seamless and organized reservation systems are the cornerstone of a hassle-free experience. Our project, meticulously crafted,
introduces a sophisticated solution for streamlining the bus booking process. As we dive into the realms of technology, witness the
convergence of user-friendly interfaces and robust database
 
management, ensuring a smooth and efficient reservation experience for both passengers and operators. Join us on this expedition as we redefine the landscape of bus travel, making reservations not just a
transaction but an experience tailored for modern-day travelers. Welcome aboard to the future of hassle-free bus reservations! "̈ ¨"ˆü×'·'  ˙+x")



def read_buses():
print("Ilh_  _ IhlReading Details of file bushlI_  hlI _  ")


df=pd.read_csv("d:/bus.csv",index_col=0) print(df)



def new_buses():
print("¿.²•—· •· ·—²•. ¿•Adding new bus in the file bus¿· .•²— ·•. ·—²•. ¿")


df=pd.read_csv("d:/bus.csv",index_col=0) print(df)
n=(input("Enter Bus no. :")) a=(input("Enter Bus Name :")) b=(input('Enter Start :'))
 
c=(input("Enter Stop :")) d=float(input("Enter Departure :")) e=float(input("Enter Arrival :"))
f=float(input("Enter duration of the journey :"))
r=int(input("Enter Frequency: ")) df.loc[n]=[a,b,c,d,e,f,r]
print(df)



def Schedule():
print(" '•‘·●·•‘●· '·Schedule of All Buses· ·•‘●''‘•●· ·") print()
df=pd.read_csv("d:/bus.csv",usecols=['busname','departure','arrival']) print(df)



def sort_buses():
print("I=□¨-" ?ˆsorting of busesIˆ? "-¨□="") print()
df=pd.read_csv("d:/bus.csv",index_col=0) df=df.sort_values('busno')
print(df)
 


def Enquiry():
print(" ˆ¨"̈üfind out Time Table a busˆ̈¨ "̈u"")

df=pd.read_csv("d:/bus.csv",index_col=0,usecols=['busname','start','arri val','duration'])
print(df)



def cancel_buses():
print("Deleting Cancelled Bus Detail++") df=pd.read_csv("d:/bus.csv",index_col=0)
print(df)
tnum=(input("enter Bus Name. :")) df.drop(tnum,axis=0,inplace=True)

print("Record of Bus Temporarily") print()
print(df)



def ticketreservation():
 
print("We have following Buses for youˆ"̈¨" ü"ˆ¨ "̈üˆ"̈ ¨"ü") print("Bus b953 to Amritsar from Haridwar")
print("For b953	")
print()
print("1. If u want to get down at Jalandar Pay Rs 1100 ") print("2. If u want to get down at Sirhind Pay Rs 800 ")
print("3. If u want to get down at Ambala Pay Rs 500 ") print()
print("Bus a247 to Shimla from Roorkee") print()
print("For a247	")
print("1. If u want to get down at Manali Pay Rs 700 ") print("2. If u want to get down at Kullu Pay Rs 500 ")
print("3. If u want to get down at Mussoriee Pay Rs 300 ") print()

busname=(input("Enter your choice of Bus no. : ")) print(busname)
x=int(input("Enter No. of your choice of stop: ")) n=int(input("How many tickets do you need: ")) if(busname=='b953'):
if(x==1):
 print("You have chosen 1st stop Jalandar") s=1100*n

elif(x==2):
print("You have chosen 2nd stop Sirhind") s=800*n

elif(x==3):
print("You have chosen 3nd stop Ambala") s=500*n

else:
print("Invalid option")


print("Please Choose Correct Bus No.:") print("Your Total Price is=",s,"\n")



if(busname=='a247'): if(x==1):
print("You have chosen 1st stop Jalandar")
s=700*n
 
elif(x==2):
print("You have chosen 2nd stop Sirhind") s=500*n

elif(x==3):
print("You have chosen 3nd stop Ambala") s=300*n

else:
print("Invalid option")


print("Please Choose Correct Bus No.:") print("Your Total Price is=",s,"\n")



def new_passenger():
print("Adding new Passenger Ticket Detail in File¸^ˆ˙-¯˛.· L†˙‘^˙^ˆ˙-¯^˛.· L†˙‘^¸¸^ˆ˙-¯˙^.· L†˛˙‘^˙¸^ˆ˙-¯^˛^‘˙†L ·.") print()
df=pd.read_csv("d:/b953.csv",index_col=0) print("b953 to Amritsar")
print(df)
 
print()
df=pd.read_csv("d:/a247.csv",index_col=0) print("a247 to Shimla")
print()
print()
print("Record of Previous Sale of Tickets") df=pd.read_csv("d:/passenger.csv")
print(df)
n=(input("Enter Bus No.:")) a=int(input("Enter tickets")) b=(input("Enter start:")) c=(input("Enter Stop:"))

r=int(input("fare:")) f=a*r
df.loc[3]=[n,a,b,c,f] print(df)



def sale():
df=pd.read_csv("d:/passenger.csv") print(df)
 
print()
print("B¯-·Total Sale of Tickets '·×'") print(df[("fare")].sum())



def exit():
while True:
user_input = input("Do you want to exit++? (yes/no): ")


if user_input == "yes":
print("Exiting the software. Goodbye!") break
elif user_input == "no":
print("Restarting the software...") menu()
continue
else:
print("Invalid input. Please enter 'yes' or 'no'.")



opt=""
opt=int(input("˙Q•What to Explore•˙Q:"))
 
if opt==1: about()
if opt==2: read_buses()
if opt==3:
new_buses() if opt==4:
Schedule()
if opt==5: sort_buses()
if opt==6: Enquiry()
if opt==7:
cancel_buses() if opt==8:
ticketreservation() if opt==9:
new_passenger() if opt==10:
sale()
if opt==11: exit()
 

