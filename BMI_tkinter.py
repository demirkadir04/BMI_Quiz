import tkinter

window = tkinter.Tk()
window.title("BMI Quiz")
window.minsize(width=450,height=300)

my_label = tkinter.Label(text="Enter your weight(kg)", font=("Arial", 15,"normal"))
my_label.place(x=120,y=30)


weight_entry = tkinter.Entry(width=20)
weight_entry.place(x=160, y=60)

my_label2= tkinter.Label(text="Enter your height(cm)",font=("Arial", 15, "normal"))
my_label2.place(x=120,y=90)


height_entry = tkinter.Entry(width=20)
height_entry.place(x=160, y=120)

result_label = tkinter.Label(text="", font=("Arial", 14))
result_label.place(x=80, y=200)

'''
def click_button():
    user_input = weight_entry.get()
    print(user_input)
    user_input2 = height_entry.get()
    print(user_input2)'''

def calculate_bmi():
    weight = weight_entry.get()
    height = height_entry.get()
    #boş kontrolü
    if weight == "" or height == "":
        result_label.config(text="Enter both weight and height")
        return

    #sayı kontrolü
    try:
        weight = float(weight)
        height = float(height)
    except ValueError:
        result_label.config(text="Enter a valid number")
        return

    #BMI hesaplama
    height_m = height / 100
    bmi = weight / (height_m ** 2)
    bmi = round(bmi, 1)

    #BMI yorumlama
    if bmi < 18.5:
        status = "Underweight"
    elif bmi < 25:
        status = "Normal weight"
    elif bmi < 30:
        status = "Overweight"
    else:
        status = "Obese"

    result_label.config(text=f"Your BMI is {bmi}\nYou are {status}")

my_button = tkinter.Button(text="Calculate",command=calculate_bmi)
my_button.place(x=195, y=180)



window.mainloop()