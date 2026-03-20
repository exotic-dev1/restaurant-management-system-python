import random
import time
from tkinter import *

def Receipt(varThali, varSalad, varBiryani, varLittiChokha,
            varChickenCurry, varPaneerTikka, varChickenTikka,
            varFishTikka, varChocoBrownie, varGulabJamun,
            varPaan, varRasmalai, varJalebi,
            varTea, varCoffee, varCola, varOrange, varWater,
            varTotal, varTAX, varServiceCharge, varPay):

    roor = Tk()
    roor.geometry("600x700+0+0")

    txt = Text(roor, width=64, height=35)
    txt.pack()

    ref = "BILL" + str(random.randint(1000, 9999))
    date = time.strftime("%d/%m/%y")

    txt.insert(END, f"Receipt Ref: {ref}\t{date}\n\n")

    txt.insert(END, f"Thali: {varThali.get()}\n")
    txt.insert(END, f"Salad: {varSalad.get()}\n")

    txt.insert(END, f"\nTotal: {varTotal.get()}")
    txt.insert(END, f"\nCGST: {varTAX.get()}")
    txt.insert(END, f"\nSGST: {varServiceCharge.get()}")
    txt.insert(END, f"\nPayable: {varPay.get()}")