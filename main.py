
from Sotrudniki import Manager

def main():
    name=input('Введите имя сотрудника:') 
    position=float(input('Введите на каком месте сотрудник:'))
    salary=float(input('Введите тарифную ставку:'))
    department=input('Введите какой отдел:')
    num_employees=int(input('Введите кол-во сотрудников в отделе:'))
    manager=Manager(name, position,salary, department, num_employees)
    manager.info()
    worked_days=int(input('Введите кол-во проработанных дней:'))
    money=manager.calc_salary(worked_days)
    print('зп сотрудника:',money)
if __name__ == '__main__':
    main()

    