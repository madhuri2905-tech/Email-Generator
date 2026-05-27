Email Generator Code Explanation :-

Line no.s 1 to 8
-> Importing Libraries:
- Importing Tkinter as tk for GUI: Graphical User Interface(main library of the code)
- Importing messagebox from Tkinter for popup box(here, used to give the warning popup)
- Importing ttk from tkinter for advanced tools(here, for the combobox - the drop down)
- Importing random for displaying the different interpreted - generated - Email

line no.s 11 to 62
-> Defining the Function generate_email()
- parameters :- - name
                - recipient
                - purpose
                - tone
                - details
- This function is created to print the generated Email.
- On line no. 14 : we are creating a dictionary called -- greetings.
- It has 3 keys and each key has 2 values.
- 1: formal - the values are formal ways to greet(Dear xxx and Respected xxx)
- 2: casual - the values are casual or normal ways to greet(Hi xxx and Hello xxx)
- 3: friendly - the values are friendly ways to greet(Hey xxx and Hi xxx)
- On line no.21 we are doing the same process but the dictionary name and the values are different.
- we have created a dictionary called -- closings.
- It has 3 keys and each key has 3 values.
- 1: formal - the values are formal ways to end a mail(respectfully, Best Regards, sincerely)
- 2: casual - the values are casual ways to end a mail(thanks, best wishes, take care)
- 3: friendly - the values are friendly ways to end a mail(see you soon, warm regards, take care)
- On line no. 28 we are creating another dictionary called -- body_templets.
- it has 4 keys and each key has 2 values.
- basically all the body content depending on the purpose is stored in the dictionary.
- 1: meeting - the values are the body content of the Email requesting on a meeting for topic given by the user in details
- 2: job - the values are the body content of the Email requesting a job opportunity on the job title given by the user in details
- 3: information - the values are the body content of the Email asking for information on the topic give by user in the details
- 4: thank you - the values are the body content of the Email thanking the recipient on the particular topic given by the user in details
- on line no.s 48, 49 and 50:
- we are randomly getting a greeting for the Email based on the tone.
- we are randomly getting a closing for the Email based on the tone.
- we are randomly getting a body for the Email based on the purpose.
- on line no.s 57 to 62:
- we are creating a variable called email which has the format stored in it
- 1: greetings
- 2: body
- 3: closing
- 4: name (the name given by the user)
- then we are returning the variavle - email

line no.s 66 to 108
-> defining the function generate_button_click()
- we are defining this function to check if the user clicked the button - generate.
- if yes, the futhur steps will continue.
- from line no.s 69 to 84:
- we are getting the name given by the user using .get()function and saving it in the variable -  name
- we are getting the recipient name from the user using the .get() and saving it in the variable - recipient
- we are getting the purpose from the user using .get() and saving it in the variable - purpose in lower case
- we are getting the tone from the user using .get() and saving it in the variable - tone in lower case
- we are getting the details from the user using .get() and saving it in the variable - details
- from line no. 97 to 100:
- we are writing a condition
- in this condition we are checking:-
    #if the name is missing.
    #if the recipient is missing.
    #if the purpose is missing.
    #if the tone is missing.
    #if the details is missing.
    #or if everything is missing.
- then a message box appears.
- It is a warning pop up.
- Please Fill All Fields : is displayed on it.
- the we are returning the message.
- from line no.s 104 to 108:
- we are saving the function generate_email in the variable : email_text
- this is done for easier axis.
- once the first generated email is printed then it is deleted on the press of generate button.
- then it recieves the other generated email

line no.s 111 to 203
-> we are setting the GUI
- first we are creating the screen...
- with it's title : email generator and sized it in 700x700
- then we configured it's bg color as light gray.
- after this we are setting the labels and entry or combobox or text box...
- name_label : we are making a label named name: with it's bg color light gray and we are giving the size of the font and type
- name_text : we are making an entry for the user to enter their name
- recipient_label : we are making a label named recipient: with it's bg color light gray and we are giving the size of the font and type
- recipient_text : we are making an entry for the user to enter the name
- purpose_label : we are making a label named purpose: with it's bg color light gray and we are giving the size of the font and type
- purpose_menu : we are making a dropdown for the user to click their purpose
- tone_label : we are making a label named tone: with it's bg color light gray and we are giving the size of the font and type
- purpose_menu : we are making a dropdown for the user to click their tone
- details_label : we are making a label named details: with it's bg color light gray and we are giving the size of the font and type
- deatails_text : we are making a entry box for the user to type their details
- then we are creating a button named generate.
- then we are creating another label and text box
- generate_label : we are making a label named Generated text: with it's bg color light gray and we are giving the size of the font and type
- generate_text : we are making a textbox for the generated email to print
- all the labels and entry or text or combo boxes are place at a particular place using tk.place(x=_,y=_).
- then we are projecting the code using .mainloop()
