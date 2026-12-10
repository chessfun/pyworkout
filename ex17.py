# In this exercise, you can assume that your Python program contains a list of
# integers. We want to print the number of different integers contained within
# that list. Thus, consider the following:
# numbers = [1, 2, 3, 1, 2, 3, 4, 1]
# With the definition provided, running len(numbers) will return 7, because
# the list contains seven elements. How can we get a result of 4, reflecting the
# fact that the list contains four different values? Write a function, called
# how_many_different_numbers, that takes a single list of integers and returns
# the number of different integers it contains.


import os


def how_many_different_numbers(numbers: list[int]) -> int:
    return len(set(numbers))


LOG_FILE_PATH = './workdata/mini-access-log.txt'

def get_ip_all(file_path: str) -> set:

    """Read through a server (e.g., Apache or nginx) log file. What were the
    different IP addresses that tried to access your server?"""
    
    ip_set = set()

    with open(file_path, encoding='utf-8') as log_file:
        for line in log_file:
            fields = line.split()
            ip_set.add(fields[0])

    # To get more information:
    # for code, ip_list in ips_by_code.items():
    #     ips_by_code[code] = Counter(ip_list)

    return ip_set


def get_all_returned_code_from_log(file_path: str) -> set:

    """Reading from that same server log, what response codes were returned
    to users? The 200 code represents “OK,” but there are also 403, 404, and
    500 errors. (Regular expressions aren’t required here but will probably
    help.)"""

    code = set()

    with open(file_path, encoding='utf-8') as log_file:
        for line in log_file:
            fields = line.split()

            if len(fields) < 9:
                continue

            code.add(fields[8])
    return code


def get_file_extensions(path: str) -> set[str]:

    """Use os.listdir to get the names of files in the current directory. What
    file extensions (i.e., suffixes following the final . character) appear in
    that directory? It’ll probably be helpful to use os.path.splitext."""
    
    extensions: set[str] = set()
    
    for name in os.listdir(path):
        if os.path.isfile(name):
            extension = os.path.splitext(name)[1][1:]
            if extension:
                extensions.add(extension)
                
    return extensions
