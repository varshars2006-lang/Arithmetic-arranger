my_list = [1, 2]

my_list.append(3)
print(my_list)

print(my_list[0])

my_list[0] = 0
print(my_list)

my_list.insert(1, 1)
print(my_list)

my_list.pop()
print(my_list)






def add_expense(expenses, amount, category):
    expenses.append({'amount': amount, 'category': category}) 
#The above statement creates a dictionary inside append function with key as 'amount' 
and value as amount and etc.

def print_expenses(expenses):
    for expense in expenses:
        print(f'Amount: {expense}, Category: {expense}')    
#The above print statement is removed and replaced with:
        print(f'Amount: {expense["amount"]}, Category: {expense["category"]}')

def total_expenses(expenses):
    pass
test = lambda x: x * 2
print(list(map(test, [2,3,5,8])))
# In the above statement,list is replaced with sum and executed as and the earlier print 
call is deleted:
print(sum(map(test, [2,3,5,8])))

#The above 3 statements- test and 2 print () are eliminated along with pass() of total_
Expenses () and code is again modified as:
def total_expenses(expenses):
    lambda expense: expense['amount']

# the below statement now includes sum() and returns:

    sum(map(lambda expense: expense['amount'],expenses))

    return sum(map(lambda expense: expense['amount'],expenses))

def filter_expenses_by_category(expenses,category):
...     lambda expense:expense['category'] == category
...     filter(lambda expense: expense['category'] == category,expenses)
...     return filter(lambda expense: expense['category'] == category, expenses)
... 
... 
... def main():
...     expenses = []
...     while True:
...        print('\nExpense Tracker')
...        print('1. Add an expense')
...        print('2. List all expenses')
...        print('3. Show total expenses')
...        print('4. Filter expenses by category')
...        print('5. Exit')
... 
...        choice=input('Enter your choice: ')
... 
...        if choice == '1':
...            amount=input()
... 
... #Now,inside input(),passing an argument ('Enter amount: ') and adding float() before it
... as it takes a str or an int as an argument and returns floating point number.The new code is
... now modified from amount=input() to:
... 
...             amount = float(input('Enter amount: '))
...             category=input('Enter category: ')
...             add_expense(expenses,amount,category)
... 
...         elif choice=='2':
...             print('\nAll Expenses:')
...             print_expenses(expenses)
... 
...         elif choice == '3':
...             print('\nTotal Expenses: ',total_expenses(expenses))
... 
...         elif choice == '4':
...             category = input('Enter category to filter: ')
...             print(f'\nExpenses for {category}:')
...             expenses_from_category = filter_expenses_by_category(expenses, category)
...             print_expenses(expenses_from_category)
...     
...         elif choice == '5':
...             print('Exiting the program.')
...             break
... main()
... 
... 
... 