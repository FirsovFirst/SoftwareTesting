# Лабораторная работа 7: Тестирование мобильного приложения

## Что установить и запустить

1. **JDK 11/17** → **Android Studio** и **Android SDK** → переменная **ANDROID_HOME** и путь к `platform-tools`, `emulator` в Path.
2. **Эмулятор:** в Android Studio создать AVD (Device Manager) и запустить его.
3. **Node.js** → **Appium 2:** `npm install -g appium`, затем `appium driver install uiautomator2`.
4. **Python:** `pip install -r requirements.txt` (в т.ч. Appium-Python-Client).

## Автотест (Appium)

- В системе задана переменная **ANDROID_HOME** (или **ANDROID_SDK_ROOT**) — путь к Android SDK (например, `C:\Users\<User>\AppData\Local\Android\Sdk`). Без неё Appium выдаст ошибку «Neither ANDROID_HOME nor ANDROID_SDK_ROOT was exported».
- Запустить эмулятор (например, Pixel 9) и дождаться загрузки Android.
- В **отдельном терминале** (где видна ANDROID_HOME): выполнить `appium`. Не закрывать этот терминал.
- В другом терминале: `pytest tests/test_appium_clock.py -v`.

Скрипт запускает приложение «Часы» на эмуляторе и выполняет одно действие (тап по вкладке «Будильник»). Если пакет «Часы» на вашем образе другой — замените `app_package` и `app_activity` в тесте (или используйте приложение «Настройки»; см. комментарии в коде).
