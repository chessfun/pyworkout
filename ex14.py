# In this exercise, I want you to create a new constant dict, called MENU,
# representing the possible items you can order at a restaurant. The keys will be
# strings, and the values will be prices (which we’ll make integers for the sake
# of simplicity). You should then write a function, restaurant, that asks the
# user to enter an order:
# * If the user enters the name of a dish on the menu, the program prints the
# price and the running total. It then asks the user again for their order.
# * If the user enters the name of a dish not on the menu, the program
# scolds the user (mildly). It then asks the user again for their order.
# * If the user enters an empty string, the program stops prompting and
# prints the total amount.

# For example, a session with the user might look like this:
# Order: sandwich
# sandwich costs 10, total is 10
# Order: tea
# tea costs 7, total is 17
# Order: elephant
# Sorry, we are fresh out of elephant today.
# Order: <enter>
# Your total is 17
# Note that you can always check to see if a key is in a dict with the in
# operator. That returns True or False.


from datetime import date, timedelta


MENU = {'sandwich': 10, 'tea': 7, 'salad': 9}


def restaurant():
    total = 0
    
    while True:
        order = input('Order: ').strip()
        
        if not order:
            break
        
        if order in MENU:
            price = MENU[order]
            total += price
            print(f'{order} is {price}, total is {total}')
        else:
            print(f'We are fresh out of {order} today')
            
    print(f'Your total is {total}')


def login_promt() -> int:

    """Create a dict in which the keys are usernames and the values are
    passwords, both represented as strings. Create a tiny login system, in
    which the user must enter a username and password. If there is a match,
    then indicate that the user has successfully logged in. If not, then refuse
    them entry. (Note: This is a nice little exercise, but please never store
    unencrypted passwords. It’s a major security risk.)"""

    ## Imagine the constants are not only this function scope
    LOGIN_SUCCESS, WRONG_USER, WRONG_PASS = 0, -1, -2
    
    users_db = {
        "admin_user": "P@ssw0rd123!",
        "johndoe_88": "kL9#mN2$xP",
        "alice_smith": "vB7&qW1*zY",
        "tech_guru": "S#4tR9!pL2",
        "maria_cloud": "mX8@jK3^nV"
    }
    
    login = input('login: ')
    input_password = input('password: ')

    if (password := users_db.get(login)):
        if password:
            print('login success!')
            return LOGIN_SUCCESS
        else:
            return WRONG_PASS
    else:
        return WRONG_USER        


TODAY = date.today()
SAMPLE_TEMPERATURES = [12.5, 14.0, 11.2, 9.8, 10.5, 13.1, 15.4]
TEMPERATURES: dict[str, float] = {
    (TODAY - timedelta(days=6 - i)).isoformat(): temp
    for i, temp in enumerate(SAMPLE_TEMPERATURES)
}


def date_temperature_promt():

    """Define a dict whose keys are dates (represented by strings) from the
    most recent week and whose values are temperatures. Ask the user to
    enter a date, and display the temperature on that date, as well as the
    previous and subsequent dates, if available."""

    def get_neighbor_temperatures(temperatures,selected):
        dates = sorted(temperatures)
        index = dates.index(selected)
        neighbors = dates[max(index - 1, 0): index + 2]
        return [(day, temperatures[day]) for day in neighbors]

    selected = input('Enter date (YYYY-MM-DD): ').strip()
    
    if selected not in TEMPERATURES:
        print('No temperature data available')
        return
    
    for day, temp in get_neighbor_temperatures(TEMPERATURES, selected):
        marker = ' (selected date)' if day == selected else ''
        print(f'{day}: {temp} °C{marker}')


FAMILY_BIRTH_DATES = {
    'Ann': date(1985, 3, 14),
    'John': date(1982, 7, 2),
    'Maria': date(2012, 11, 25),
}


def another_promt() -> None:

    """Define a dict whose keys are names of people in your family, and whose
    values are their birth dates, as represented by Python date objects. Ask the
    user to enter the name of someone in your family, and have the program
    calculate how many days old that person is."""
    
    def days_alive(birth_date: date, today: date) -> int:
        return (today - birth_date).days
    
    name = input('Enter name: ').strip()
    birth_date = FAMILY_BIRTH_DATES.get(name)
    if birth_date is None:
        print(f'Name {name} not found.')
        return
    print(f'Age by days: {days_alive(birth_date, date.today())}')
