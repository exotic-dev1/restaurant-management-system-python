def TotalCost(varThali, varSalad, varBiryani, varLittiChokha,
              varChickenCurry, varPaneerTikka, varChickenTikka,
              varFishTikka, varChocoBrownie, varGulabJamun,
              varPaan, varRasmalai, varJalebi,
              varTea, varCola, varCoffee, varOrange, varWater,
              varTotal, varTAX, varServiceCharge, varPay):
    m1 = float(varThali.get())
    m2 = float(varSalad.get())
    m3 = float(varBiryani.get())
    m4 = float(varLittiChokha.get())
    m5 = float(varChickenCurry.get())
    m6 = float(varPaneerTikka.get())
    m7 = float(varChickenTikka.get())
    m8 = float(varFishTikka.get())
    m9 = float(varChocoBrownie.get())
    m10 = float(varGulabJamun.get())
    m11 = float(varPaan.get())
    m12 = float(varRasmalai.get())
    m13 = float(varJalebi.get())
    m14 = float(varTea.get())
    m15 = float(varCola.get())
    m16 = float(varCoffee.get())
    m17 = float(varOrange.get())
    m18 = float(varWater.get())

    iTotal = ( m1 * 350 + m2 * 159 + m3 * 199 + m4 * 79 + m5 * 259 + m6 * 199 + m7 * 299 + m8 * 299 + m9 * 89 + m10 * 59 + m11 * 50 + m12 * 30 + m13 * 75 + m14 * 30 + m15 * 45 + m16 * 40 +
                m17 * 70 + m18 * 20 )

    striTotal = 'Rs.', str(iTotal)
    varTotal.set(striTotal)

    TAX = (9 / 100) * iTotal
    strTAX = 'Rs.', str('%.2f' % TAX)
    varTAX.set(strTAX)


    service_charge = 0.1 * iTotal
    strService_charge = "Rs.", str(service_charge)
    varServiceCharge.set(strService_charge)

    strPay = 'Rs.', str('%.2f' % (iTotal + TAX + service_charge))
    varPay.set(strPay)