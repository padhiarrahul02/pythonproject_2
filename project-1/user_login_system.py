


print('Create Your Account  ')
while True:
    user = input('User name:')
    password = int((input('Password:')))

    print('Your Account has been created sucessfully:)')
    print('Log In Now >>')

    user1 = input('Username:')
    password1 =int((input('password:')))

    if user == user1 and password == password1:
        print('Log In Successfully:)')
        break
        
    else:
        print('Invalid Cradential !')
        print('Try again >>')
        