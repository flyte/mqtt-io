<!--
***************************************************************************************
DO NOT EDIT README.md DIRECTLY, IT'S GENERATED FROM README.md.j2 USING generate_docs.py
***************************************************************************************
-->

# MQTT IO

_Documentation version: `develop`_

[![Discord](https://img.shields.io/discord/713749043662290974.svg?label=Chat%20on%20Discord&logo=discord&logoColor=ffffff&color=7389D8&labelColor=6A7EC2)](https://discord.gg/gWyV9W4)

Exposes general purpose inputs and outputs (GPIO), hardware sensors and serial devices to an MQTT server. Ideal for single-board computers such as the Raspberry Pi.

## Supported Hardware

Hardware support is provided by specific GPIO, Sensor and Stream modules. It's easy to add support for new hardware and the list is growing fast.

### GPIO Modules

  - Beaglebone GPIO (`beaglebone`)
  - DockerPi 4 Channel Relay GPIO (`dockerpi`)
  - Linux Kernel 4.8+ libgpiod 1.x (`gpiod`)
  - Linux Kernel 5.10+ libgpiod v2, e.g. Raspberry Pi 5 (`gpiod2`)
  - GPIO Zero (`gpiozero`)
  - MCP23017 IO expander (`mcp23017`)
  - Orange Pi GPIO (`orangepi`)
  - PCF8574 IO expander (`pcf8574`)
  - PCF8575 IO expander (`pcf8575`)
  - PiFace Digital IO 2 (`piface2`)
  - Raspberry Pi GPIO (`raspberrypi`)
  - Sunxi Board (`sunxi`)
  - XL9535/PCA9535/TCA9535 IO expander (`xl9535`)

### Sensors

  - ADS1x15 analog to digital converters (`ads1x15`)
  - ADXL345 Digital Accelerometer Sensor

Mandatory:
- chip_addr

Optional:
- output_g (set True if output in g). default:m*s²

Output:
- x (in m*s²)
- y (in m*s²)
- z (in m*s²) (`adxl345`)
  - AHT20 temperature and humidity sensor (`aht20`)
  - AS3935 Ligntning Sensor

Example configuration:

sensor_modules:
  - name: AS3935_Sensor
    module: as3935
    pin: 17
    auto_filter: True
    indoor: True

sensor_inputs:
  - name: distance
    module: AS3935_Sensor
    digits: 4
    interval: 5
    type: distance

Module Options
--------------
See also:
https://www.embeddedadventures.com/datasheets/AS3935_Datasheet_EN_v2.pdf
https://github.com/fourstix/Sparkfun_CircuitPython_QwiicAS3935/blob/master/sparkfun_qwiicas3935.py
https://github.com/fourstix/Sparkfun_CircuitPython_QwiicAS3935/blob/master/examples

pin:                 Interrupt GPIO Pin
auto_filter:         Set noise_level, mask_disturber and watchdog_threshold automatically.
                     Default: True
indoor:              Set whether or not the sensor should use an indoor configuration.
                     Default: True
lightning_threshold: number of lightning detections required before an
                     interrupt is raised.
                     Default: 1
watchdog_threshold:  This function returns the threshold for events that trigger the IRQ
                     Pin. Only sensitivity threshold values 1 to 10 allowed.
                     Default: 2
spike_rejection:     This setting, like the watchdog threshold, can help determine
                     between false events and actual lightning. The shape of the spike is
                     analyzed during the chip's signal validation routine. Increasing this
                     value increases robustness at the cost of sensitivity to distant
                     events.
                     Default: 2
noise_level:         The noise floor level is compared to a known reference voltage. If
                     this level is exceeded the chip will issue an interrupt to the IRQ pin,
                     broadcasting that it can not operate properly due to noise (INT_NH).
                     Check datasheet for specific noise level tolerances when setting this
                     register.
                     Default: 2
mask_disturber       Setting this True or False will change whether or not disturbers
                     trigger the IRQ pin.
                     Default: False
division_ratio:      The antenna is designed to resonate at 500kHz and so can be tuned
                     with the following setting. The accuracy of the antenna must be within
                     3.5 percent of that value for proper signal validation and distance
                     estimation. The division ratio can only be set to 16, 32, 64 or 128.
                     Default: 16
tune_cap:            This setting will add capacitance to the series RLC antenna on the
                     product. It's possible to add 0-120pF in steps of  8pF to the antenna.
                     The Tuning Cap value will be set between 0 and 120pF, in steps of 8pF.
                     If necessary, the input value is rounded down to the nearest 8pF.
                     Default: 0

Sensor Options
--------------

type:                The following types are supported:
                     last:      last lightning in unix timestamp format
                     distance:  distance of last lightning in km
                     energy:    energy of last lightning (no unit, no physical meaning)
                     number:    number of lightning events since start (`as3935`)
  - BH1750 light level sensor (`bh1750`)
  - BME280 temperature, humidity and pressure sensor (`bme280`)
  - BME680 temperature, humidity and pressure sensor (`bme680`)
  - BMP085 temperature and pressure sensor (`bmp085`)
  - DHT11/DHT22/AM2302 temperature and humidity sensors (`dht22`)
  - DS18S20/DS1822/DS18B20/DS1825/DS28EA00/MAX31850K temperature sensors (`ds18b`)
  - ENS160 Air Quality Sensor

sensor_modules:
  - name: ens160
    module: ens160
    chip_addr: 0x53
    temperature_compensation: 25
    humidity_compensation: 50

sensor_inputs:
  - name: air_quality
    module: ens160
    interval: 10
    digits: 0
    type: aqi

  - name: volatile_organic_compounds
    module: ens160
    interval: 10
    digits: 0
    type: tvoc

  - name: eco2
    module: ens160
    interval: 10
    digits: 0
    type: eco2 (`ens160`)
  - Flowsensor: Generic Flow Rate Sensor

Example configuration:

sensor_modules:
  - name: yfs201
    module: flowsensor

sensor_inputs:
  - name: flow_rate1
    module: yfs201
    pin: 0
    digits: 0
    interval: 10
    factor: 0.2

Factor can be calculated from Pulse characteristcs (dicumentation):

From YF-S201 manual:
  Pulse Characteristic: F = 7 * Q (L/MIN).
  Pulse frequency (Hz) / 7.0 = flow rate in L/min
  ==> Factor = 7.0

From YF-DN50 manual:
  Pulse Characteristic: F = 0.2 * Q (L/MIN).
  Pulse frequency (Hz) / 0.2 = flow rate in L/min
  ==> Factor = 0.2

If you use "factor = 1", the sensor module returns the frequency in Hertz (Hz). (`flowsensor`)
  - Frequencycounter: Generic Frequency Counter

Example configuration:

sensor_modules:
  - name: frequency
    module: frequencycounter

sensor_inputs:
  - name: flow_rate1
    module: frequency
    pin: 0
    digits: 0
    interval: 10 (`frequencycounter`)
  - HCSR04 ultrasonic range sensor (connected to the Raspberry Pi on-board GPIO) (`hcsr04`)
  - INA219 DC current sensor (`ina219`)
  - LM75 temperature sensor (`lm75`)
  - MCP3008 analog to digital converter (`mcp3008`)
  - MCP3xxx analog to digital converter via GPIOZero (`mcp3xxx`)
  - MH-Z19 NDIR CO2 sensor (`mhz19`)
  - PMS5003 Particulate Matter Sensor (`pms5003`)
  - SHT4x temperature and humidity sensor (`sht4x`)
  - TSL2561 luminosity sensor (`tsl2561`)
  - VEML 6075 UV sensor (`veml6075`)
  - VEML7700 luminosity sensor (`veml7700`)

### Streams

  - PN532 NFC/RFID reader (`pn532`)
  - Serial port (`serial`)
  - USB (`usb`)
  - USB HID (`usb_hid`)

## Installation

_Requires Python 3.6+_

`pip3 install mqtt-io`

## Execution

`python3 -m mqtt_io config.yml`

## Configuration Example

Configuration is written in a YAML file which is passed as an argument to the server on startup.



The following example will configure the software to do the following:

- Publish MQTT messages on the `home/input/doorbell` topic when the doorbell is pushed and released.
- Subscribe to the MQTT topic `home/output/port_light/set` and change the output when messages are received on it.
- Periodically read the value of the LM75 sensor and publish it on the MQTT topic `home/sensor/porch_temperature`.
- Publish any data received on the `/dev/ttyUSB0` serial port to the MQTT topic `home/serial/alarm_system`.
- Subscribe to the MQTT topic `home/serial/alarm_system/send` and send any data received on that topic to the serial port.

```yaml
mqtt:
  host: localhost
  topic_prefix: home

# GPIO
gpio_modules:
  # Use the Raspberry Pi built-in GPIO
  - name: rpi
    module: raspberrypi

digital_inputs:
  # Pin 0 is an input connected to a doorbell button
  - name: doorbell
    module: rpi
    pin: 0

digital_outputs:
  # Pin 1 is an output connected to a light
  - name: porch_light
    module: rpi
    pin: 1

# Sensors
sensor_modules:
  # An LM75 sensor attached to the I2C bus
  - name: lm75_sensor
    module: lm75
    i2c_bus_num: 1
    chip_addr: 0x48

sensor_inputs:
  # The configuration of the specific sensor value to use (LM75 only has temperature)
  - name: porch_temperature
    module: lm75_sensor

# Streams
stream_modules:
  # A serial port to communicate with the house alarm system
  - name: alarm_system
    module: serial
    device: /dev/ttyUSB0
    baud: 9600
```