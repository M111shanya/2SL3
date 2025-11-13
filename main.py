import pandas as pd
import matplotlib.pyplot as plt
from logger import log_to_csv

LINK = "weather_prediction_dataset.csv"

class WeatherStats:
    @log_to_csv
    def __init__(self, LINK):
        self.data = None
        self.source = LINK
        self.month_sun_stats = None

    @log_to_csv
    def load_data(self):
        try:
            self.data = pd.read_csv(self.source)
            print("Данные успешно загружены")
            return self
        except FileNotFoundError:
            print(f"Не удалось найти файл по ссылке {self.source}")
            return None
        except Exception as ex:
            print(f"Произоршла ошибка {ex}")
            return None

    @log_to_csv
    def prepare_data(self):
        if self.data is None:
            print("Данные не загружены. Сначала вызовите метод load_data().")
            return self

        self.data["DATE"] = pd.to_datetime(self.data["DATE"], format="%Y%m%d")

        self.data["Is_shyne"] = self.data["BASEL_sunshine"] > 0

        self.data["Month_name"] = self.data["DATE"].dt.month_name()

        print(f"Подготовка данных завершена")

        return self
    
    @log_to_csv
    def analyze_shune_day(self):
        if self.data is None:
            print("Данные не загружены. Сначала вызовите метод load_data().")
            return self
        
        self.month_sun_stats = self.data.groupby('Month_name')['Is_shyne'].sum()
        print("Солнечные дни проанализированны.")
        return self
    
    @log_to_csv
    def diagramma(self):
        if self.month_sun_stats is None:
            print("Данные не проанализированы. Сначала вызовите analyze_sunny_days().")
            return
        
        self.month_sun_stats.plot(kind='bar', figsize=(12, 7), color='skyblue', edgecolor='black')
    
        plt.title('Статистика количества солнечных дней по месяцам', fontsize=16)
        plt.xlabel('Месяц', fontsize=12)
        plt.ylabel('Количество дней', fontsize=12)
        plt.xticks(rotation=45, ha='right') 
        plt.grid(axis='y', linestyle='--')

        plt.savefig('sunny_days_stats.png')
    
        print("График успешно сохранен в файл sunny_days_stats.png")
        
        return self


def main():
    year_stats = WeatherStats(LINK)
    year_stats.load_data().prepare_data().analyze_shune_day().diagramma()


if __name__ == "__main__":
    main()
