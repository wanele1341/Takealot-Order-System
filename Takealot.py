import csv 

with open("Takealot_order.csv", "w" , newline = "")as csvfile:
   writer = csv.writer(csvfile )

   writer.writerow(["Cust_name" , "Product_name" , "Price" , "Quantity" , "Status" , "Total"])

   while True:
    try:
        Cust_name = input("Enter customer name:")
        Product_name = input("Enter product name :") 
        
        Price = float(input("Enter product price :"))
        Quantity = int(input("Enter how many product : "))

        if Quantity <= 0:
           print("Impossible Quantity cannot be less than zero!!!")
        
        Status = input("Enter Order status:")

        Total = Price * Quantity
        
        if Status == "Delivered":
           print(f"The Total Revenue : {Total}")
        elif Status == " ":
           print("Status Invalid!!!")
        else:
           print("N/A")
        
        writer.writerow([Cust_name, Product_name, Price, Quantity, Status,Total])

    except ValueError:
        print("Invalid input, Price and Quantity must be Numbers or Integers")
         
        continue
    
    choice = input("Do you want to order more items :")
    if choice == "No".lower():
       break
    
    print ("Data saved to Takealot_order.csv")


try:
   with open("Takealot_order.csv", "r", newline= "")as file:
      reader = csv.reader(file)

      for row in reader:
         print(row) 

except FileNotFoundError:
   print("File not found")    