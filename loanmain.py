#loan calc
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
option1_done = False
option_for_graph = False
def interface():
   print("----WELOME TO LOAN DOCK----\n\n--1) enter the loan site\n--2) show the graph\n--3) show/save the table\n--4) show information")
   enter = input("\nenter here: ")
   try:
      if enter=="1":
         system()
      while option1_done == False:
         enter = input("\nre-enter here a value as you have to do option 1 before you continue!: ")
         if enter=="1":
            system()
      if enter=="2":
         graph_show()     
      elif enter=="3":
         print_table()
      while option_for_graph == False:
            enter = input("\nre-enter here a value as you have to do option 3 before you continue! \n u can interact with the other option: ")
            if enter=="1":
               system()
            elif enter=="2":
               graph_show()
            elif enter=="3":
               print_table()
      if enter=="4":
         recommendation()
   except:
      print("something went wrong!")

def system():
   global option1_done
   option1_done = True
   global df
   global yearly_saving_half
   global calculate_loan
   global years
   global monthly_saving

   loan = int(input("How much is your loan?: "))
   rate = float(input("what rate did they say (%) : "))
   years = int(input("how many years do u have to pay the loan back?: "))
   job = float(input("how much do you earn at your job? (monthly): "))
   extra = float(input("In a month how much do u spend on groceries, equipment and more?: "))
   house_rent = float(input("In a month how much is your house rest: "))
   month = 12

   def calculate_loan(years):
      loan_interest = loan * (1+(rate/100))**years
      return loan_interest

   principle = calculate_loan(years) - loan
   monthly_pay = calculate_loan(years) / (years * month)
   monthly_saving = job - (extra+house_rent)

   def yearly_saving_half():
      yearlypay = (monthly_saving * (month-6))-monthly_pay
      return yearlypay

   data= {"loan":[loan],
                "monthly pay":[monthly_pay],
                "total loan":[calculate_loan(years)],
                "principle":[principle],
                "job pay":[job],
                "savings":[monthly_saving],
                "yearly pay (saving)":[yearly_saving_half() * 2]
                }

   df = pd.DataFrame(data)
   #option1_done = True
   interface()
def print_table():
   print(df)
   interface()

def graph_show():
   global option_for_graph
   option_for_graph = True
   global xcords
   global y_yearly_cords
   global ycords

   #system calculation
   x = 0
   ycords = []
   xcords = []
   y_yearly_cords =[]
   monthly_saving_Y = 0
   x = 0
   month_count = 0
   year_month = years + 1/12
   while month_count <= year_month:

    value = calculate_loan(month_count)
    y_yearly_cords.append(monthly_saving_Y)
    monthly_saving_Y += monthly_saving
    ycords.append(value)
    xcords.append(x)
    x += 1
    month_count += 1/12
    
   print(ycords)
   print(xcords)
   print(y_yearly_cords)
   ycords2 = np.array(ycords)
   

   plt.plot(xcords,ycords2,label="the loan")
   plt.plot(xcords,y_yearly_cords, color="green",label="savings cumulating over the years")
   plt.title("Your income and loan")
   plt.legend()
   plt.xlabel("month") 
   plt.ylabel("cost £")
   plt.show()
      
   interface() 
def recommendation():
   for i in range(len(xcords)):
      if y_yearly_cords[i] > ycords[i]:
         print(f"you will reach your loan at {xcords[i]} months")
         if xcords[i] > xcords[(len(xcords)-1)]/2:
            print("ur prices are too high and u havent payed the loan half of the loan year, try to reduce your spending")
         if y_yearly_cords[len(y_yearly_cords)-1] < ycords[len(ycords)-1]:
            print("you will not reach your loan in time, try to reduce your spending")
         break
   interface()
      



interface()