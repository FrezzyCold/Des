@echo off
echo.
echo Сброс сетевых настроек до стандартных...
echo Пожалуйста, подождите...
echo.

:: Очистка DNS-кэша
echo 1. Очистка DNS-кэша...
ipconfig /flushdns

:: Сброс хоста DNS
echo 2. Сброс DNS клиента...
net stop dnscache
net start dnscache

:: Очистка ARP-кэша
echo 3. Очистка ARP-кэша...
arp -d *

:: Сброс Winsock (восстановление стека TCP/IP)
echo 4. Сброс Winsock и протоколов TCP/IP...
netsh winsock reset
netsh int ip reset

:: Сброс IPv4 и IPv6
echo 5. Сброс IPv4 и IPv6 конфигурации...
netsh interface ipv4 reset
netsh interface ipv6 reset

:: Автоматическое получение IP и DNS
echo 6. Установка автоматического получения IP и DNS...
netsh interface ip set address name="Ethernet" source=dhcp
netsh interface ip set dns name="Ethernet" source=dhcp
netsh interface ip set address name="Wi-Fi" source=dhcp
netsh interface ip set dns name="Wi-Fi" source=dhcp

:: Сброс прокси
echo 7. Сброс настроек прокси...
netsh winhttp reset proxy

:: Обновление конфигурации
echo 8. Обновление сетевой конфигурации...
ipconfig /release
ipconfig /renew

echo.
echo ✅ Сброс сетевых настроек завершён.
echo Рекомендуется перезагрузить компьютер.
pause
