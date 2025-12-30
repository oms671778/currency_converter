current_rate={'ind':90,'jap':155,'Ger':0.85,'china':7,'rus':80}
currency_amount=int(input('Enter currency USD: '))
cum=str(input('Enter in which currency you want to convert ind,jap,Ger,china,rus: '))
if cum=="ind":
    convert_amount=current_rate.get('ind')*currency_amount
    print('the value in ruppes is',convert_amount)
elif cum=="jap":
    convert_amount=current_rate.get('jap')*currency_amount
    print('the value in yen is',convert_amount)
elif cum=="Ger":
    convert_amount=current_rate.get('Ger')*currency_amount
    print('the value in euro is',convert_amount)
elif cum=="china":
    convert_amount=current_rate.get('china')*currency_amount
    print('the value in chinese Yuan is',convert_amount)
elif cum=="rus":
    convert_amount=current_rate.get('rus')*currency_amount
    print('the value in ruble is',convert_amount)
else:
    print('invalid enter')