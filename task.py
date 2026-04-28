import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items
    @property
    def number_items(self):
        return self.__number_items
    
    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.__name_items.append(name)
            self.__number_items += 1
    
    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        else:
            self.__name_items.remove(name)
            self.__number_items -= 1
    
    def check_amount(self):
        total = []

        for item in self.__name_items:
            price = self.__item_price[item]
            total.append(price)
        
        total_sum = sum(total)

        if self.__number_items > 10:
            return total_sum * 0.9
        else:
            return total_sum
    
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []

        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)
                total.append(self.__item_price[item])
        
        total_sum = sum(total)
        if self.__number_items > 10:
            total_sum *= 0.9
        
        return total_sum * 0.2
    
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []

        for item in self.__name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)
                total.append(self.__item_price[item])
        
        total_sum = sum(total)
        if self.__number_items > 10:
            total_sum *= 0.9

        return total_sum * 0.1
    
    def total_tax(self):
        tax_10 = self.ten_percent_tax_calculation()
        tax_20 = self.twenty_percent_tax_calculation()
        return tax_10 + tax_20
    
    @staticmethod
    def get_telephone_number(telephone_number):
        if type(telephone_number) != int:
            raise ValueError('Необходимо ввести цифры')
        elif len(str(telephone_number)) != 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        else:
            return f'+7{telephone_number}'
    
    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()

        date = [
            ['год', lambda x: x.year],
            ['месяц', lambda x: x.month],
            ['день', lambda x: x.day],
            ['часы', lambda x: x.hour],
            ['минуты', lambda x: x.minute],
            ['секунды', lambda x: x.second],
            ['микросекунды', lambda x: x.microsecond],
            ['таймзона', lambda x: x.tzinfo]
        ]

        for name, func in date:
            date_and_time.append(f'{name}: {func(now)}')

        return date_and_time

register = OnlineSalesRegisterCollector()

try:
    register.add_item_to_cheque('молоко')
    register.add_item_to_cheque('чипсы')
    print(f'В чеке: {register.name_items}')
except Exception as e:
    print(f'Ошибка: {e}')

print(f'Общая сумма: {register.check_amount()} руб.')
print(f'НДС 20%: {register.twenty_percent_tax_calculation()} руб.')
print(f'НДС 10%: {register.ten_percent_tax_calculation()} руб.')
print(f'Итого налогов: {register.total_tax()} руб.')
for i in range(9):
    register.add_item_to_cheque('печенье')
print(f'Количество товаров: {register.number_items}')
print(f'Сумма со скидкой 10%: {register.check_amount()} руб.')

try:
    print(f'Телефон: {register.get_telephone_number(9001112233)}')
except ValueError as e:
    print(f'Ошибка телефона: {e}')

for line in register.get_date_and_time():
    print(f' {line}')