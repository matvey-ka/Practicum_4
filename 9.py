answer = input("Собака короткошёрстной породы? ").lower()
match answer:
    case 'да':
        answer = input('Рост собаки менее 50 см? ').lower()
        match answer:
            case 'да':
                answer = input('У собаки короткий хвост? ').lower()
                match answer:
                    case 'да':
                        print('Английский бульдог')
                    case 'нет':
                        answer = input('У собаки длинные уши? ').lower()
                        match answer:
                            case 'да':
                                print('Гончая')
                            case 'нет':
                                answer = input('У собаки короткое тело? ').lower()
                                match answer:
                                    case 'да':
                                        print('Мопс')
                                    case 'нет':
                                        print('Чихуахуа')
            case 'нет':
                answer = input('Собака весит более 50 кг? ').lower()
                match answer:
                    case 'да':
                        print('Датский дог')
                    case 'нет':
                        print('Фоксхаунд')
    case 'нет':
        answer = input('Рост собаки менее 50 см? ').lower()
        match answer:
            case 'да':
                answer = input('У собаки доброжелательный характер? ').lower()
                match answer:
                    case 'да':
                        print('Кокер-спаниэль')
                    case 'нет':
                        print('Ирландский сеттер')
            case 'нет':
                answer = input('У собаки рост менее 70 см? ').lower()
                match answer:
                    case 'да':
                        answer = input('У собаки длинные уши? ').lower()
                        match answer:
                            case 'да':
                                print('Большой вандейский грифон')
                            case 'нет':
                                print('Колли')
                    case 'нет':
                        answer = input('Окрас рыжий с белыми отметинами? ').lower()
                        match answer:
                            case 'да':
                                print('Сенбернар')
                            case 'нет':
                                answer = input('Белоснежный окрас? ').lower()
                                match answer:
                                    case 'да':
                                        print('Ирландский волкодав')
                                    case 'нет':
                                        print('Ньюфаундленд')