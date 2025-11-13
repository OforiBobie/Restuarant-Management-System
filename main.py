import tkinter as tk
def claculate_total():
    total=0
    total+= int(pizza_qty.get())*800
    total+= int(burger_qty.get())*450
    total+= int(coffee_qty.get())*150
    result_label.config(text=f"Total Bill: USD {total}")
#window setup
root=tk.Tk()
root.title("Simples Restauant System")
root.geometry("300x300")

#Ttile
tk.Label(root, text="🍽️Ofori's cafe",font=("Arial",16,"bold")).pack(pady=10)
#menu items
tk.Label(root,text="Pizza(USD 800)").pack()
pizza_qty=tk.Entry(root)
pizza_qty.insert(0,"0")
pizza_qty.pack()
tk.Label(root,text="Burger(USD 450)").pack()
burger_qty=tk.Entry(root)
burger_qty.insert(0,"0")
burger_qty.pack()
tk.Label(root,text="Coffee(USD 150)").pack()
coffee_qty=tk.Entry(root)
coffee_qty.insert(0,"0")
coffee_qty.pack()
#button
tk.Button(root,text="Calculate Total",command=claculate_total,bg="green",fg="white").pack(pady=10)
#result label
result_label=tk.Label(root, text="Total Bill: USD 0",font=("Arial",12,"bold"))
result_label.pack(pady=10)
#run the app
root.mainloop()