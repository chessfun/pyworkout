# Another use for dicts is to accumulate data over the life of a program. In this
# exercise, you’ll use a dict for just that.
# Specifically, write a function, get_rainfall, that tracks rainfall in a number
# of cities. Users of your program will enter the name of a city; if the city name
# is blank, then the function prints a report (which I’ll describe) before exiting.
# If the city name isn’t blank, then the program should also ask the user how
# much rain has fallen in that city (typically measured in millimeters). After the
# user enters the quantity of rain, the program again asks them for a city name,
# rainfall amount, and so on—until the user presses Enter instead of typing the
# name of a city.
# When the user enters a blank city name, the program exits—but first, it
# reports how much total rainfall there was in each city.


import re
from collections import defaultdict, Counter


def get_rainfall():
    rainfall = defaultdict(int)
    
    while True:
        city_name = input('Enter city name: ')

        if not city_name:
            break
        mm_rain = input('Enter mm rain: ')
        rainfall[city_name] = rainfall.get(city_name, 0) + int(mm_rain)

    for city, rain in rainfall.items():
        print(f'{city}: {rain}')


def get_rainfall2():

    """Instead of printing just the total rainfall for each city, print the total
    rainfall and the average rainfall for reported days. Thus, if you were to
    enter 30, 20, and 40 for Boston, you would see that the total was 90 and
    the average was 30."""
    
    rainfall = defaultdict(list)
    
    while True:
        city_name = input('Enter city name: ')

        if not city_name:
            break
        mm_rain = input('Enter mm rain: ')
        rainfall[city_name].append(mm_rain)# = rainfall.get(city_name, 0) + int(mm_rain)

    print('rainfall report:')
    for city, rain in rainfall.items():
        total = sum(rain)
        average = float(total) / len(rain)
        print(f'{city} total {total} mm, in average {average} mm a rainy day')



LOG_FILE_PATH = './workdata/mini-access-log.txt'

def get_ips_by_code(file_path: str) -> defaultdict[str, list[str]]:

    """Open a log file from a Unix/Linux system—for example, one from the
    Apache server. For each response code (i.e., three-digit code indicating
    the HTTP request’s success or failure), store a list of IP addresses that
    generated that code."""
    
    ips_by_code: defaultdict[str, list[str]] = defaultdict(list)

    with open(file_path, encoding='utf-8') as log_file:
        for line in log_file:
            fields = line.split()
            if len(fields) < 9:
                continue
            ip = fields[0]
            code = fields[8]
            ips_by_code[code].append(ip)

    # To get more information:
    # for code, ip_list in ips_by_code.items():
    #     ips_by_code[code] = Counter(ip_list)

    return ips_by_code


TEXT_FILE = './workdata/ex06.txt'


def print_word_length_report(file_path: str) -> None:

    """Read through a text file on disk. Use a dict to track how many words of
    each length are in the file—that is, how many three-letter words, four-
    letter words, five-letter words, and so on. Display your results."""
    
    length_counts: defaultdict[int, int] = defaultdict(int)

    with open(file_path, encoding='utf-8') as text_file:
        for line in text_file:
            for word in re.findall(r'\w+', line):
                length_counts[len(word)] += 1

    for length, count in sorted(length_counts.items()):
        print(f'{length}-letter words: {count}')
