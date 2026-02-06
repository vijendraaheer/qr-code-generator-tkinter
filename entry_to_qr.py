import tkinter as tk 
import qrcode as qr 
from PIL import Image, ImageTk

def show():
    text = data.get()
    img = qr.make(text)
    img.save("vk.png")
    pic = Image.open('vk.png')
    photo = ImageTk.PhotoImage(pic)
    label.configure(image= photo)
    label.image = photo


root = tk.Tk()
root.geometry("500x500")
root.title("ENTERY TO QR")
bg = "#55f6ff"
font=('Arial', 12)
root.configure(bg=bg)

tk.Label(root, text='QR CODE GENERATOR', bg=bg ,font=('Arial', 12, 'bold')).place(x=170,y=30)
data = tk.Entry(root, width=30, font=font)
data.place(x=130, y=60)
tk.Button(root, text="Generate QR", command= show, font=('Arial', 12, 'bold'),bg=bg,fg= "#000000", border=2, relief='ridge', overrelief='groove').place(x=200,y=90)
label = tk.Label(root, bg=bg)
label.place(x= 120, y=130)
    
root.mainloop()