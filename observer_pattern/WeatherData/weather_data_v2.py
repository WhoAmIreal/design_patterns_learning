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
            observer.update()     # 松耦合，不关系观察者具体实现，调用其update方法，由观察者自己去获取需要的数据
            

    def set_measurements(self, temperature: float, humidity: float, pressure: float) -> None:    
        self.temperature = temperature
        self.humidity = humidity
        self.pressure = pressure
        self.notify_observers() 

# 定义接口，不关心具体实现，所有包含update方法的类都可以作为Observer
# 优势：1）更清晰的类型提示；2）更好的IDE支持拼；3）代码更易于理解和维护
class Observer(Protocol):   
    def update(self) -> None:
        ...             

# 包含update函数，是Observer接口的具体实现，不需要显式继承Observer接口
class CurrentConditionsDisplay:
    def __init__(self, weather_data: WeatherData) -> None:
        self.weather_data = weather_data
        self.weather_data.register_observer(self)     

    def update(self) -> None:
        self.temperature = self.weather_data.temperature
        self.humidity = self.weather_data.humidity
        self.pressure = self.weather_data.pressure   
        self.display()
    
    def display(self) -> None:
        temperature = self.temperature
        humidity    = self.humidity
        pressure    = self.pressure   
        print(f"Current conditions: {temperature}°C, {humidity}% humidity, {pressure} hPa")

class StatsDisplay:
    def __init__(self, weather_data: WeatherData) -> None:
        self.weather_data = weather_data
        self.weather_data.register_observer(self)     

    def update(self) -> None:
        humidity = self.weather_data.humidity
        pressure = self.weather_data.pressure   
        print(f"Stats: {humidity}% humidity, {pressure} hPa")  
        
class ForecastDisplay:
    def __init__(self, weather_data: WeatherData) -> None:
        self.weather_data = weather_data
        self.weather_data.register_observer(self)     

    def update(self) -> None:
        temperature = self.weather_data.temperature
        humidity = self.weather_data.humidity
        pressure = self.weather_data.pressure   
        print(f"Forecast: {temperature}°C, {humidity}% humidity, {pressure} hPa")   

class WeatherStation:
    def __init__(self) -> None:
        weather_data = WeatherData(0.0, 0.0, 0.0)
        current_display = CurrentConditionsDisplay(weather_data)     
        stats_display = StatsDisplay(weather_data)     
        forecast_display = ForecastDisplay(weather_data)

        weather_data.set_measurements(25.0, 65.0, 1013.0)     
        weather_data.set_measurements(30.0, 70.0, 1012.0)
        weather_data.set_measurements(27.0, 78.0, 1010.0)


if __name__ == "__main__":
    weather_station = WeatherStation()
