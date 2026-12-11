def calculate_fire_risk(temp_c, humidity, wind_kmh, days_no_rain):
    score = 0
    
    if temp_c >= 35:
        score += 35
    elif temp_c >= 28:
        score += 20
    elif temp_c >= 20:
        score += 10

    if humidity <= 25:
        score += 30
    elif humidity <= 45:
        score += 15
    else:
        score += 5

    if wind_kmh >= 25:
        score += 20
    elif wind_kmh >= 12:
        score += 10

    score += min(days_no_rain * 2, 15)
    return min(score, 100)

def estimate_emissions(hectares, forest_type):
    factors = {
        "1": ("Хвойний ліс", 110),
        "2": ("Листяний ліс", 75),
        "3": ("Степ / суха трава", 18)
    }
    name, factor = factors.get(forest_type, ("Змішана зона", 60))
    co2_tons = hectares * factor
    trees_to_recover = int(co2_tons * 45)
    return name, co2_tons, trees_to_recover

def main():
    print("=== FireGuard: Система моніторингу пожежної небезпеки та спеки ===")
    print("1. Оцінити ризик виникнення пожежі за погодою")
    print("2. Розрахувати екологічні збитки (викиди CO2)")
    choice = input("\nОберіть режим (1 або 2): ").strip()

    if choice == "1":
        try:
            temp = float(input("Температура повітря (°C): "))
            hum = float(input("Відносна вологість повітря (%): "))
            wind = float(input("Швидкість вітру (км/год): "))
            dry_days = int(input("Скільки днів не було дощу: "))

            risk = calculate_fire_risk(temp, hum, wind, dry_days)
            print(f"\nІндекс пожежної небезпеки: {risk}/100")

            if risk >= 75:
                print("СТАТУС: КРИТИЧНИЙ РІВЕНЬ (Надзвичайна пожежна небезпека).")
                print("Рекомендації: заборона на відвідування лісів, посилений моніторинг дронами, контроль теплових ударів у населення.")
            elif risk >= 45:
                print("СТАТУС: ВИСОКИЙ РИСК.")
                print("Рекомендації: обмежити розведення вогню, перевірити запаси води та попередити місцеві служби.")
            else:
                print("СТАТУС: ПОМІРНИЙ / НИЗЬКИЙ РИЗИК.")
                print("Рекомендації: стандартний моніторинг.")
        except ValueError:
            print("Помилка: введіть числові значення.")

    elif choice == "2":
        try:
            area = float(input("Площа загоряння (у гектарах): "))
            print("Тип території: 1 - Хвойний ліс, 2 - Листяний ліс, 3 - Степ/трава")
            f_type = input("Ваш вибір (1/2/3): ").strip()

            name, co2, trees = estimate_emissions(area, f_type)
            print(f"\nТип екосистеми: {name}")
            print(f"Орієнтовні викиди вуглекислого газу: {co2:.1f} тонн CO2")
            print(f"Для відновлення екосистеми потрібно висадити близько {trees} дерев.")
        except ValueError:
            print("Помилка: введіть коректну площу.")
    else:
        print("Невірний вибір режима.")

if __name__ == "__main__":
    main()
