#Step 1: Database (Already Good )

#You already created:

#users
#expenses

# Just ensure:

#ALTER TABLE expenses 
#ADD CONSTRAINT fk_user 
#FOREIGN KEY (user_id) REFERENCES users(user_id);

#Step 2: Python Implementation

# Import Required Modules
#import mysql.connector
#from functools import reduce
#from abc import ABC, abstractmethod

#class AbstractExpense(ABC):
    
    #@abstractmethod
    #def add_expense(self):
        #pass
#class User:
    #def __init__(self, name):
     #   self.__name = name   # private variable

    #def get_name(self):
       #return self.__name

#class Expense(User, AbstractExpense):
    
    #def __init__(self, name, db):
        #super().__init__(name)   # super usage
        #self.db = db

    #Method Overriding
    #def add_expense(self, user_id, amount, category, description, date):
        #cursor = self.db.cursor()
        #query = """INSERT INTO expenses (user_id, amount, category, description, date)
        #           VALUES (%s, %s, %s, %s, %s)"""
        #values = (user_id, amount, category, description, date)
        #cursor.execute(query, values)
        #self.db.commit()
        #print("Expense Added Successfully")

def view_expenses(db, user_id):
    cursor = db.cursor()
    query = """
    SELECT u.name, e.amount, e.category, e.description, e.date
    FROM users u
    JOIN expenses e ON u.user_id = e.user_id
    WHERE u.user_id = %s
    """
    cursor.execute(query, (user_id,))
    
    for row in cursor.fetchall():
        print(row)

        #def filter_by_category(expenses, category):
    #return list(filter(lambda x: x['category'] == category, expenses))


def filter_by_date(expenses, date):
    return [exp for exp in expenses if exp['date'] == date]

#def total_expense(expenses):
    amounts = list(map(lambda x: x['amount'], expenses))
    total = reduce(lambda x, y: x + y, amounts)
    return total

#def category_spending(expenses):
    categories = set(exp['category'] for exp in expenses)
    
    result = {
        cat: sum(exp['amount'] for exp in expenses if exp['category'] == cat)
        for cat in categories
    }
    return result

#def update_expense(db, exp_id, amount):
    cursor = db.cursor()
    cursor.execute("UPDATE expenses SET amount=%s WHERE exp_id=%s", (amount, exp_id))
    db.commit()


def delete_expense(db, exp_id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM expenses WHERE exp_id=%s", (exp_id,))
    db.commit()

 #def monthly_report(expenses):
    report = {}
    
    #for exp in expenses:
        #month = exp['date'].strftime("%Y-%m")
        #report[month] = report.get(month, 0) + exp['amount']
    
    #return report 

  #def highest_expense(expenses):
    #return reduce(lambda x, y: x if x['amount'] > y['amount'] else y, expenses)    

    #def smart_insight(expenses):
    #category_data = category_spending(expenses)
    #max_category = max(category_data, key=category_data.get)
    
    #print(f" You are spending too much on {max_category}")

    