import machine
import utime
# دانانی پینەکان
mq5_sensor = machine.Pin(22, machine.Pin.IN)  
led = machine.Pin(25, machine.Pin.OUT) 
print("سیستەمی چاودێری غاز MQ5 دەستپێدەکات...")

try:
    while True:
        # خوێندنەوەی باری هەستەوەرەکە
        # لێرە تێبینی: کاتێک غاز هەیە، پینی D0 نزمە (0)
        # کاتێک غاز نییە، پینی D0 بەرزە (1)
        sensor_value = mq5_sensor.value()
        
        if sensor_value == 0:  # غاز هەیە
            led.on()  # لیدی داگیرسێنە
        else:  # غاز نییە
            led.off()  # لیدی کوژێنەوە
        # چاوەڕوانی کەمێک بۆ دووبارە خوێندنەوە
        utime.sleep(0.5)

except KeyboardInterrupt:
    print("\nسیستەم وەستا")
    led.off()  # لیدی کوژێنەوە