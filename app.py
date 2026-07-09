
import tkinter as tk
import random,time

S=[
"Python is fun and easy to learn.",
"Practice typing every day to improve.",
"Consistency beats talent in programming.",
"Debugging makes you a better developer.",
"Small steps lead to big success."
]

class App:
    def __init__(self,r):
        self.r=r
        r.title("Typing Speed Test")
        r.geometry("700x400")
        self.start=None
        self.sent=""
        tk.Label(r,text="Typing Speed Test",font=("Arial",18,"bold")).pack(pady=8)
        self.lbl=tk.Label(r,wraplength=650,font=("Arial",13),fg="blue")
        self.lbl.pack()
        self.txt=tk.Text(r,height=5,width=70,font=("Arial",12))
        self.txt.pack(pady=10)
        self.txt.bind("<Key>",self.begin)
        self.out=tk.Label(r,font=("Arial",12))
        self.out.pack()
        f=tk.Frame(r);f.pack(pady=10)
        tk.Button(f,text="Check",command=self.check,width=12).grid(row=0,column=0,padx=5)
        tk.Button(f,text="New",command=self.new,width=12).grid(row=0,column=1,padx=5)
        tk.Button(f,text="Exit",command=r.destroy,width=12).grid(row=0,column=2,padx=5)
        self.new()

    def new(self):
        self.sent=random.choice(S)
        self.lbl.config(text=self.sent)
        self.txt.delete("1.0",tk.END)
        self.out.config(text="")
        self.start=None

    def begin(self,e):
        if self.start is None:
            self.start=time.time()

    def check(self):
        t=self.txt.get("1.0",tk.END).strip()
        if not t or self.start is None:
            self.out.config(text="Type the sentence first!",fg="red");return
        sec=max(time.time()-self.start,1e-6)
        wpm=round(len(t.split())/sec*60,1)
        o=self.sent
        c=sum(1 for a,b in zip(o,t) if a==b)
        acc=round(c/max(len(o),1)*100,1)
        self.out.config(text=f"Time: {sec:.1f}s\nWPM: {wpm}\nAccuracy: {acc}%",fg="green")

root=tk.Tk()
App(root)
root.mainloop()
