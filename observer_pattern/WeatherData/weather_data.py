"""
Title: weather_data
Description: This script demonstrates the use of a standard header template.
Author: xiongji
Date: 2026-02-07
Version: 1.0

Usage:
    python weather_data.py [arguments]

Notes:
    - This script does XYZ.

Changelog:
    2026-02-07 - xiongji
 - Initial creation
    2026-02-07 - xiongji
 - Description of changes made
"""

from dataclasses import dataclass, field
from typing import List, Protocol   

@dataclass
class WeatherData:
    temperature: float
    humidity: float
    pressure: float
    observers: List["Observer"] = field(default_factory=list)   

    def register_observer(self, observer: "Observer") -> None:
        self.observers.append(observer)     

    def remove_observer(self, observer: "Observer") -> None:
        self.observers.remove(observer)     

    def notify_observers(self) -> None:
        for observer in self.observers:
            observer.update(self.temperature, self.humidity, self.pressure)     
            

    def set_measurements(self, temperature: float, humidity: float, pressure: float) -> None:    
        self.temperature = temperature
        self.humidity = humidity
        self.pressure = pressure
        self.notify_observers() 

# 定义接口，不关心具体实现，所有包含update方法的类都可以作为Observer
# 优势：1）更清晰的类型提示；2）更好的IDE支持拼；3）代码更易于理解和维护
class Observer(Protocol):   
    def update(self, temperature: float, humidity: float, pressure: float) -> None:
        ...             

class CurrentConditionsDisplay:
    def __init__(self, weather_data: WeatherData) -> None:
        self.weather_data = weather_data
        self.weather_data.register_observer(self)     

    def update(self, temperature: float, humidity: float, pressure: float) -> None:
        print(f"Current conditions: {temperature}°C, {humidity}% humidity, {pressure} hPa")

if __name__ == "__main__":
    weather_data = WeatherData(0.0, 0.0, 0.0)     
    current_display1 = CurrentConditionsDisplay(weather_data)     
    current_display2 = CurrentConditionsDisplay(weather_data)     
    weather_data.set_measurements(25.0, 65.0, 1013.0)     
    weather_data.set_measurements(30.0, 70.0, 1012.0)
    weather_data.set_measurements(27.0, 78.0, 1010.0)
