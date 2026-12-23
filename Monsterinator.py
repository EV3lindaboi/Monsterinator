from PIL import ImageTk, ImageDraw
from PIL import Image as PILImage
from tkinter import *
from tkinter import messagebox, filedialog
import random
random.seed()
gen_opt = 0 #option 1, 8x8 sprite generated, option 2 is 8x16, with the value equaling to 1

def open_help():
    help = Toplevel(main)
    help.iconbitmap("icon.ico")
    help.title("Help!")
    help.geometry("400x300")
    help.resizable(False, False)
    Label(help, text="There are 3 colored buttons.\nPress one of them to change its color.\nThe 3 colors will be used\nfor the sprite.\n\nThere is another button that will\nswitch between Type 1 and Type 2.\n Type 1 generation will generate an\n8x8 sprite and mirror it\nthroughout the 16x16 canvas.\nType 2 generation will generate an\n8x16 sprite and mirror it once.\n\nClick Generate to make your sprite.\nClick Save to export it as an image.", font = small_font_setting).pack()

def save_color(color):
    global color1, color2, color3
    #global inputtxt
    if color == color1:
        color1 = inputtxt.get("1.0", "end-1c")
        color1button.config(bg=color1)
    elif color == color2:
        color2 = inputtxt.get("1.0", "end-1c")
        color2button.config(bg=color2)
    elif color == color3:
        color3 = inputtxt.get("1.0", "end-1c")
        color3button.config(bg=color3)
    colorchanger.destroy()

def change_color(color):
    global color1, color2, color3
    global inputtxt
    global colorchanger
    colorchanger = Toplevel(main)
    colorchanger.iconbitmap("icon.ico")
    colorchanger.title("Change color")
    colorchanger.geometry("300x100")
    colorchanger.resizable(False, False)
    Label(colorchanger, text="Enter desired color below\n(hexadecimal, start with #)", font=small_font_setting).pack()
    inputtxt = Text(colorchanger, height=1,width=7,font=small_font_setting)
    savecolorbut = Button(colorchanger, text="Save", font=small_font_setting,command=lambda:save_color(color))
    inputtxt.pack()
    savecolorbut.pack()

def update_sprite_type():
    global gen_opt
    if gen_opt == 0:
        spritetypebutton.config(text="Type 2")
        gen_opt = 1
    elif gen_opt == 1:
        spritetypebutton.config(text="Type 1")
        gen_opt = 0

color1 = "#A9A9A9" #default value, can be changed
color2 = "#545454" #default value, can be changed
color3 = "#000000" #default value, can be changed

def generate():
    canvas.config(bg = "white")
    if gen_opt == 0:
        for i in range(0,80,10):
            for j in range(0, 80, 10):
                colorchosen = random.choice(['#FFFFFF',color1,color2,color3])
                canvas.create_rectangle((j,i), (j+10, i+10), fill=colorchosen,outline=colorchosen)
                canvas.create_rectangle((160-j, i), (160-j - 10, i + 10), fill=colorchosen, outline=colorchosen)
                canvas.create_rectangle((j, 160-i), (j + 10, 160 - i - 10), fill=colorchosen, outline=colorchosen)
                canvas.create_rectangle((160 - j, 160 - i), (160 - j - 10, 160 - i - 10), fill=colorchosen, outline=colorchosen)

                draw_shadow.rectangle([(j,i), (j+10, i+10)], fill=colorchosen,outline=colorchosen)
                draw_shadow.rectangle([(160-j-10, i), (160-j, i + 10)], fill=colorchosen, outline=colorchosen)
                draw_shadow.rectangle([(j, 160-i-10), (j + 10, 160 - i)], fill=colorchosen, outline=colorchosen)
                draw_shadow.rectangle([(160 - j-10, 160 - i-10), (160 - j, 160 - i)], fill=colorchosen, outline=colorchosen)

    if gen_opt == 1:
        for i in range(0,160,10):
            for j in range(0, 80, 10):
                colorchosen = random.choice(['#FFFFFF', color1, color2, color3])
                canvas.create_rectangle((j, i), (j + 10, i + 10), fill=colorchosen, outline=colorchosen)
                canvas.create_rectangle((160-j, i), (160-j - 10, i + 10), fill=colorchosen, outline=colorchosen)

                draw_shadow.rectangle([(j, i), (j + 10, i + 10)], fill=colorchosen, outline=colorchosen)
                draw_shadow.rectangle([(160 - j - 10, i), (160 - j, i + 10)], fill=colorchosen, outline=colorchosen)

def save_pic():
    global image_shadow
    file_name = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG", ".png")])
    image_shadow = image_shadow.resize((16, 16), resample= 0)#0 is nearest filtering (the best)
    image_shadow.save(file_name)
    messagebox.showinfo("Monsterinator", "Image is saved as " + str(file_name))

main = Tk()
main.title("Monsterinator")
main.geometry('550x300')
main.resizable(False, False)
main.iconbitmap("icon.ico")

big_font_setting = ("Terminal", 25)
small_font_setting = ("Terminal", 15)

#flavor text
text1 = Label(main, text="Monsterinator", font=big_font_setting)
text1.place(x=0, y=0)

text2 = Label(main, text="A random sprite generator for \nmonsters and other entities.\nCreated by EV3!", font=small_font_setting, anchor='w', justify="left")
text2.place(x=0, y=35)

#result
frame1 = LabelFrame(main, text="Generated Monster", font=small_font_setting, padx=10, pady=10)
frame1.place(x = 340,y = 0)

canvas = Canvas(frame1, width=160, height=160, bg='white')
canvas.pack()

#doing work with canvases and pillow is hacky in nature, ugh
image_shadow = PILImage.new(mode = "RGB", size = (160, 160), color = "white")
draw_shadow = ImageDraw.Draw(image_shadow)

#this shall let you change the palette and the sprite type: 8x8 based (one sprite rotated to achieve 16x16) or 8x16 sprite with a mirrored version alongside
frame2 = LabelFrame(main, text="Generator Settings", font=small_font_setting, padx=10, pady=10)
frame2.place(x = 0,y = 100)

text3 = Label(frame2, text="Palette: ", font=small_font_setting)
text3.grid(row = 0, column = 0)

frame_palette = LabelFrame(frame2, relief=FLAT)
frame_palette.grid(row = 0, column = 1)

color1button = Button(frame_palette, bg = color1, height=1, width=3, command=lambda:change_color(color1))
color1button.grid(row = 0, column = 2)
color1button.grid(row = 0, column = 1)

color2button = Button(frame_palette, bg = color2, height=1, width=3, command=lambda:change_color(color2))
color2button.grid(row = 0, column = 2)

color3button = Button(frame_palette, bg = color3, height=1, width=3, command=lambda:change_color(color3))
color3button.grid(row = 0, column = 3)

text4 = Label(frame2, text="Sprite type: ", font=small_font_setting)
text4.grid(row = 1, column = 0)

spritetypebutton = Button(frame2, text = "Type 1", command = update_sprite_type, font = small_font_setting)
spritetypebutton.grid(row = 1, column = 1)

#2 important buttons
gen_btn = Button(main, text="Generate", font=small_font_setting, command = generate)
gen_btn.place(x = 0, y = 204)
save_btn = Button(main, text="Save", font=small_font_setting, command = save_pic)
save_btn.place(x = 400, y = 206)

#help button i guess
help_btn = Button(main, text="Help!", font=small_font_setting, command = open_help)
help_btn.place(x = 485, y = 268)

main.mainloop()
