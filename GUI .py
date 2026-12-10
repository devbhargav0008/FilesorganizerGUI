import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
win = tk.Tk() 
win.title("Aautomation Project")
win.geometry("600x600")
label = tk.Label(win, text="File Organizer", font=("Arial", 20))
label.pack()
def choose_folder():
    global folder
    folder = filedialog.askdirectory()
    label_folder = tk.Label(win, text=f"Selected Folder: {folder}")
    label_folder.pack()
button_choose = tk.Button(win, text="Choose Folder", command=choose_folder)
button_choose.pack(pady=10)   
def organize_files():
    import os
    import shutil 
    files = os.listdir(folder)
    pdf = r"C:\Users\HP\Downloads\PDFs"
    images = r"C:\Users\HP\Downloads\Images"
    music = r"C:\Users\HP\Music"
    videos = r"C:\Users\HP\Videos"
    text = r"C:\Users\HP\Text"
    documents = r"C:\Users\HP\Docx"
    downloads = r"C:\Users\HP\Downloads"
    os.makedirs(pdf, exist_ok=True)
    os.makedirs(images, exist_ok=True)
    os.makedirs(music, exist_ok=True)
    os.makedirs(videos, exist_ok=True)
    os.makedirs(text, exist_ok=True)
    os.makedirs(documents,exist_ok = True)
    for file in files:
        source = os.path.join(folder, file)                                         
        try:
            if file.endswith(".pdf"):
                shutil.move(source, pdf)
            elif file.endswith(".jpg"):
                shutil.move(source, images) 
            elif file.endswith(".png"):
                shutil.move(source, images)
            elif file.endswith(".jpeg"):
                shutil.move(source, images)
            elif file.endswith(".mp3"):
                shutil.move(source, music)       
            elif file.endswith(".mp4"):
                shutil.move(source, videos)            
            elif file.endswith(".docx"): 
                shutil.move(source, documents)                   
        except Exception as e:
            print(f"Couldn't move {file}")
            print(e)
    messagebox.showinfo("Success", "Files organized successfully!")
button = tk.Button(win, text="Organize Files", command=organize_files)
button.pack(pady=10)
win.mainloop()