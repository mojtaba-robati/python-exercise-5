inventory = {}

while True:
    print('\n1. Zakhire kala')
    print('2. Sabt foroush')
    print('3. Gozaresh kalahaye ro be etmam')
    print('4. Mohasebe arzesh kol anbar')
    print('5. Namayesh anbar')
    print('6. Khoroj')
    choice = input('Entekhab shoma: ')

    if choice == '1':
        name = input('Nam kala: ')
        price = int(input('Gheymat vahed (Rial): '))
        qty = int(input('Tedad mojoodi: '))
        if name in inventory:
            inventory[name]['price'] = price
            inventory[name]['quantity'] += qty
        else:
            inventory[name] = {'price': price, 'quantity': qty}
        print('Kala zakhire shod.')
    elif choice == '2':
        name = input('Nam kala: ')
        if name in inventory:
            sell_qty = int(input('Tedad foroush: '))
            if sell_qty <= 0:
                print('Tedad namotabar ast.')
            elif sell_qty > inventory[name]['quantity']:
                print('Mojoodi kafi nist.')
            else:
                inventory[name]['quantity'] -= sell_qty
                print('Foroush sabt shod.')
        else:
            print('Kala peyda nashod.')
    elif choice == '3':
        found = False
        for name, info in inventory.items():
            if info['quantity'] <= 5:
                print(f"{name}: {info['quantity']} adad")
                found = True
        if not found:
            print('Kalaye ro be etmami vojud nadarad.')
    elif choice == '4':
        total_value = 0
        for name, info in inventory.items():
            total_value += info['price'] * info['quantity']
        print('Arzesh kol riali anbar:', total_value, 'Rial')
    elif choice == '5':
        if len(inventory) == 0:
            print('Anbar khali ast.')
        else:
            for name, info in inventory.items():
                print(f"{name} - Gheymat: {info['price']} Rial | Mojoodi: {info['quantity']}")
    elif choice == '6':
        break
    else:
        print('Gozine namotabar ast.')
