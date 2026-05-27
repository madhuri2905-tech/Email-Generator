#importing tkinter 
import tkinter as tk
#importing messagebox for the popup
from tkinter import messagebox
#importing ttk for the dropdown widgit
from tkinter import ttk
#importing random to print the E-mail
import random

#defining the function generate_email to print the generated E-mail
def generate_email(name,recipient,purpose,tone,details):
    #creating a dictionary named greeting to store the diff. types of greetings(formal,casual,friendly)
    #each type has 2 to ways to greet...
    greetings = {
        'formal':[f'Dear {recipient},', f'Respected {recipient},'],
        'casual':[f'Hi {recipient},', f'Hello {recipient},'],
        'friendly':[f'Hey {recipient},', f'Hi {recipient},']
    }
    #creating a dictionary named as closing to store the diff. types of closing(formal,casual,friendly)
    #each type has 3 ways to have the closing...
    closings = {
        'formal':['Sincerely','Best Regards','Respectfully'],
        'casual':['Thanks','Best Wishes','Take Care'],
        'friendly':['See You Soon', 'Warm Regards', 'Take Care']
    }
    #creating a dictionary named body_templets to store the body content...
    #each option has 2 ways to write the body...
    body_templets = {
        'meeting':[
            f'I hope this message finds you well. I writing to request a meeting regarding {details}. Please let me know your availability',
            f'I would like to schedule a disscussion about {details}. Kindly share a sutiable time for you.'
        ],
       'job':[
           f'I am reaching out to express my interest in {details}. I believe my skills and background make me a strong fit.',
           f'I am writing to apply for {details}. Please find my resume attached to your review.'
       ],
       'information':[
           f'I would like to get more information about {details}. Please share the necessary details at your convenience.',
           f'I reaching out to inquire regarding {details}. Any help would be greatly appreciated.'
       ],
       'thank you':[
           f'Thank you so much with your support with {details}. It means a lot to me.',
           f'I really appriciate your assistance regarding {details}. Your held is invaluable.'
       ]    
    }

    #printing the parts of email randomly based on the user's option chosen
    greeting = random.choice(greetings.get(tone, greetings['formal']))
    closing = random.choice(closings.get(tone, closings['formal']))
    body = random.choice(body_templets.get(purpose, ['I am writing regarding'+ details]))

    #making a variable named email to have the format stored in it
    #1st - greeting
    #2nd - body
    #3rd - closing
    #4th - the user's name
    email = f'''{greeting}
{body}
{closing}
{name}'''
    #returning the variable
    return email

#creating another function named generate_button_click() to check if the user clicked the button(generate)
#if True the the variable email is printed or returned
def generate_button_clicked():
    #we are fetching the name from what user typed in the label - your name
    #saving it in the variable named as : name
    name = name_text.get()
    #we are fetching the recipient name from what the user typed in the label - recipient name
    #saving it in the variable named as : recipient
    recipient = recipient_text.get()
    #we are fetching the purpose from what the user clicked from the drop down - purpose
    #saving it in the variable named as : purpose
    #we are getting them in lower case
    purpose = purpose_menu.get().lower()
    #we are fetching the tone from what the user clicked from the drop down - tone
    #saving it in the variable named as : tone
    #we are getting them in lower case
    tone = tone_menu.get().lower()
    #we are fetching the details from what the user had typed in the lable - details
    #saving it in the variable named as : details
    #we are stripping it
    details = details_text.get().strip()

    #we are writing a condition...in this condition we are checking:-
    #if the name is missing.
    #if the recipient is missing.
    #if the purpose is missing.
    #if the tone is missing.
    #if the details is missing.
    #or if everything is missing.
    #___ when the user is filling the details...
    #then a messagebox pops up with a show warning
    #and - Please Fill All Fields is written on it.
    #it is titled as - Input Error
    if not name or not recipient or not purpose or not tone or not details:
        messagebox.showwarning('Input Error','Please Fill All Fields')
        #returning the messgae.
        return 
    
    #saving the generate email function in the variable email_text
    #this is done for easy axis
    email_text = generate_email(name,recipient,purpose,tone,details)
    #deleting the generated text.
    generate_text.delete('1.0', tk.END)
    #inserting the email_text
    generate_text.insert(tk.END, email_text)
    
#setting the screen
root = tk.Tk()
#naming the window as - Email generator
root.title("Email Generator")
#setting the size as length - 700 and breadth - 700
root.geometry("700x700")
#configuring the background colour as light gray
root.configure(bg="light gray")

# Your Name...
#creating a label named - Your Name:
#with it's bg colour - light gray and bold font
name_label = tk.Label(root, text="Your Name:", font=("Consolas", 11,'bold'), bg="light gray")
#setting the x and y axis of the label
name_label.place(x=50, y=30)
#creating the entry for the user to enter their name
name_text = tk.Entry(root) 
#setting the x and y coordinates of the entry
name_text.place(x=200, y=30)

# Recipient Name...
#creating a label named - Recipient Name:
#with it's bg color - light gray and bold font
recipient_label = tk.Label(root, text="Recipient Name:", font=("Consolas", 11,'bold'), bg="light gray")
#settinng the x and y axis of the label
recipient_label.place(x=50, y=80)
#creating the entry for the user to enter the recipient's name
recipient_text = tk.Entry(root) 
#setting the x and y axis of the entry
recipient_text.place(x=200, y=80)

# Purpose...
#creating a label named - Purpose:
#with it's bg color - ligh gray with bold font
purpose_label = tk.Label(root, text="Purpose:", font=("Consolas", 11,'bold'), bg="light gray")
#setting the x and y axis of the label
purpose_label.place(x=50, y=130)
#creating a dropdown using ttk.Combobox with the values:-
#thank you
#meeting
#job
#information
#with the width of the box - 40cm
purpose_menu = ttk.Combobox(root,values=["thank you", "meeting", "job", "information"],width=40)
#setting the x and y axis of the combobox
purpose_menu.place(x=200, y=130)

# Tone...
#creating a label named - Tone:
#with it's bg color - light gray with bold font
tone_label = tk.Label(root, text="Tone:", font=("Consolas", 11,'bold'), bg="light gray")
#setting the x and y axis of the label
tone_label.place(x=50, y=180)
#creating a dropdown using ttk.Combobox with the values:-
#formal
#casual
#friendly
#with the width of the box - 40cm
tone_menu = ttk.Combobox(root,values=["formal", "casual", "friendly"],width=40)
#setting the x and y axis of the combobox
tone_menu.place(x=200, y=180)

# Details...
#creating a label named - Details:
#with it's bg color - light gray with bolf font
details_label = tk.Label(root, text="Details:", font=("Consolas", 11,'bold'), bg="light gray")
#setting the x and y axis of the label
details_label.place(x=50, y=230)
#creating the entry for the user to type the details
details_text = tk.Entry(root) 
#setting the x and y axis of the entry
details_text.place(x=200, y=230)

# Generate Button...
#creating a button using the function tk.Button()
#naming the button as - Generate Email
#putting the command as - generate_button_click
btn = tk.Button(root,text="Generate Email",command=generate_button_clicked,font=("Consolas", 11,'bold'),bg="light blue")
#setting th x and y axis
btn.place(x=260, y=300)

# Generated Email...
#creating a label named - Generated Email
#with bg color - light gray with bol font
generate_label = tk.Label(root,text="Generated Email:",font=("Consolas", 11,'bold'),bg="light gray")
#setting x and y axis of it
generate_label.place(x=50, y=360)
#generating a text box for the generated email to be printed
generate_text = tk.Text(root, height=15, width=90)
#setting the x and y axis of it
generate_text.place(x=50, y=390)

#projection of the whole code
root.mainloop()
