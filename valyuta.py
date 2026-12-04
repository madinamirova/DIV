import requests # internete http sorgusu gondermek ( API )
import sys # termialda yazdiqimiz arqumetleri oxumaq ucun;

BASE_URL="https://api.frankfurter.dev/v2/rate/"

def cevirme(base, target):
    url=f"{BASE_URL}{base}/{target}" #-string ilə tam ünvanı qurur. 
    #Məsələn base="USD", target="EUR" olduqda nəticə https://api.frankfurter.dev/v2/rate/USD/EUR olur
    responce=requests.get(url) #Həmin ünvana GET sorğusu göndərir. Brauzerdə linki açmaq kimidir
    data=responce.json() #Serverdən gələn JSON cavabını Python lüğətinə (dict) çevirir
    return data["rate"] #Lüğətdən "rate" açarının dəyərini götürür, məsələn 0.92

file_name, base , target , amount = sys.argv #sys.argv terminalda yazdığınız hər şeyin siyahısıdır.
amount=float(amount)

rate=cevirme(base , target) #Funksiya çağırılır və məzənnə alınır,
converted_amount=amount*rate #Məbləğ məzənnəyə vurulur: 
print(f"{amount} {base} = {converted_amount} {target}")


# cd ~/Desktop/div
# python3 valyuta.py USD EUR 100
