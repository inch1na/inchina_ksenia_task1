print('что надеть?')

temperature = input('температура выше 20 и ниже 30 градусов?')

if temperature == 'yes':
    is_rainy = input('есть осадки?')
    if is_rainy == 'yes':
        print('футболку, шорты и дождевик')
    elif is_rainy == 'no':
        print('футболку и шорты')

elif temperature == 'no':
    temperature = input('температура выше 0 градусов?')
    if temperature == 'no':
        print('пуховик')
    elif temperature == 'yes':
        is_rainy = input('есть осадки?')
        if is_rainy == 'no':
            print('пальто')
        elif is_rainy == 'yes':
            is_raining_heavily = input('осадки сильные?')
            if is_raining_heavily == 'no':
                print('пальто и дождевик')
            elif is_raining_heavily == 'yes':
                print('пальто, резиновые сапоги и зонт')