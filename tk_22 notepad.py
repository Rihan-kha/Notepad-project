from tkinter import *
import tkinter.messagebox as ms
import tkinter.filedialog as fld
import os


if __name__ == "__main__":
    root=Tk()
    root.geometry("500x400")
    root.title("Untitled - Notepad")
    scrollbar=Scrollbar(root)
    scrollbar.pack(side=RIGHT,fill=Y)
    text=Text(root, yscrollcommand=scrollbar.set, undo=TRUE)
    text.pack(expand=TRUE, fill=BOTH)
    scrollbar.config(command=text.yview)
    

    def new_file():
        global menu1m1
        file = menu1m1
        if menu1m1 == None and text.get(1.0,END) == None:
            cho=ms.askyesno("Notepad", "Do you want to save the file")
            if cho == TRUE:
                file = fld.asksaveasfilename(initialfile = "Untitled.txt", 
                defaultextension=".txt", 
                filetypes = [("All Files", "*.*"), ("Text Documents", "*.txt")])
                if file =="":
                    file = None
                else:
                    f = open(file,"w" )
                    f.write(text.get(1.0, END))
                    f.close()
                    root.title(os.path.basename(file)+ "-Notepad")
         
         
        root.title("Untitled - Notepad")
        menu1m1 = None
        text.delete(1.0, END)
    
    def open_file():
        global menu1m1
        menu1m1 = fld.askopenfilename(defaultextension=".txt", filetypes = [("All Files", "*.*"),
         ("Text Documents", "*.txt")])
        if menu1m1 == "":
            menu1m1 = None
        else :
            root.title(os.path.basename(menu1m1) + " - Notepad")
            text.delete(1.0, END)
            f = open(menu1m1, "r")
            text.insert(1.0, f.read())
            f.close()
    
    
    def save():
        global menu1m1
        file = menu1m1
        if file == None :
            file = fld.asksaveasfilename(initialfile = "Untitled.txt", 
            defaultextension=".txt",  filetypes = [("All Files", "*.*"), ("Text Documents", "*.txt")])
            if file =="":
                file = None
            else:
                # save as a new file
                f = open(file, "w" )
                f.write(text.get(1.0, END))
                f.close()
                root.title(os.path.basename(file)+ "-Notepad")
        else:
            f = open(file, "w")
            f.write(text.get(1.0, END))
            f.close()
    
    def save_as():
        global menu1m1
        file = menu1m1
        file = fld.asksaveasfilename(initialfile = "Untitled.txt", 
        defaultextension=".txt", 
        filetypes = [("All Files", "*.*"), ("Text Documents", "*.txt")])
        if file =="":
            file = None
        else:
            f = open(file,"w" )
            f.write(text.get(1.0, END))
            f.close()
            root.title(os.path.basename(file)+ "-Notepad")
    
    
    def cut():
        text.event_generate(("<<Cut>>"))
    
    def copy():
        text.event_generate(("<<Copy>>"))
    
    def paste():
        text.event_generate(("<<Paste>>"))

    def undo():
        text.edit_undo()
        
    def redo():
        text.edit_redo()

    def save_changes():
        text.edit_reset()

   
    def need_help():
        ms.showerror("Notepad", '''No help Available
        Sorry!''')


    
    def about():
        fl=ms.askyesnocancel("Notepad", "Do you want code ")
        if fl ==TRUE:
            ms.showinfo("Notepad", '''No code available''')
        elif fl == FALSE or fl == None :
            ms.showinfo("Notepad", '''Good ! you did not chose yes
otherwise you will get slaped 🤣🤣🤣😁😂''')

    
    menu1=Menu(root)
    menu1m1=Menu(menu1, tearoff=0)
    menu1m1.add_command(label="New File...", command=new_file)
    menu1m1.add_command(label="Open File", command=open_file)
    menu1m1.add_command(label="Save", command=save)
    menu1m1.add_command(label="Save as", command=save_as)
    menu1m1.add_separator()
    menu1m1.add_command(label="Close windows", command=quit)
    
    menu1.add_cascade(label="File", menu=menu1m1)
    
    menu1m2=Menu(menu1 , tearoff=0)
    menu1m2.add_command(label="Undo", command=undo)
    menu1m2.add_command(label="Redo", command=redo)
    menu1m2.add_separator()
    menu1m2.add_command(label="Cut", command=cut)
    menu1m2.add_command(label="Copy", command=copy)
    menu1m2.add_command(label="paste", command=paste)
    menu1m2.add_separator()
    menu1m2.add_command(label="save changes", command=save_changes)
    
    menu1.add_cascade(label="Edit", menu=menu1m2)
    
    menu1m3=Menu(menu1, tearoff=0)
    menu1m3.add_command(label="Help", command=need_help)
    menu1m3.add_command(label="About", command=about)
    
    menu1.add_cascade(label="Help", menu=menu1m3)
    
    root.config(menu=menu1)
    
    
    
    root.mainloop()