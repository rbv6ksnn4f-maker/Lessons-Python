"""Показываем погоду в выбранном городе через OpenWeatherMap и pyowm."""

import os
from getpass import getpass
from pyowm import OWM


def main() -> None:
    ключ = os.getenv("OPENWEATHER_API_KEY")
    if not ключ:
        ключ = getpass("Введите API-ключ OpenWeather (ввод скрыт): ").strip()
    else:
        ключ = ключ.strip()

    if not ключ:
        print("API-ключ не введен")
        return

    город = input("Введите город: ").strip()
    if not город:
        print("Название города не введено")
        return

    try:
        менеджер = OWM(ключ).weather_manager()
        погода = менеджер.weather_at_place(город).weather
    except Exception as ошибка:
        текст_ошибки = str(ошибка).lower()
        if (
            "401" in текст_ошибки
            or "unauthorized" in текст_ошибки
            or "invalid api key" in текст_ошибки
        ):
            print(
                "OpenWeather отклонил API-ключ. Проверьте, что он скопирован полностью, "
                "не отозван и уже активирован."
            )
        elif "404" in текст_ошибки or "not found" in текст_ошибки:
            print("Город не найден. Проверьте название и попробуйте снова.")
        else:
            print("Не удалось получить погоду:", ошибка)
        return

    температура = погода.temperature("celsius")
    print("\nПогода в городе", город)
    print("Описание:", погода.detailed_status)
    print("Температура:", температура["temp"], "°C")
    print("Ощущается как:", температура.get("feels_like", "нет данных"), "°C")
    print("Влажность:", погода.humidity, "%")
    print("Ветер:", погода.wind().get("speed", "нет данных"), "м/с")
    print("Облачность:", погода.clouds, "%")


if __name__ == "__main__":
    main()
