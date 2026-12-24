#DISCLAIMER:
#I have no idea how the datetime module works. Every time i have attempted to learn it it resulted in me 
#wanting to hurt myself. Since i want to remain sane i used AI to write part of this file.

import datetime

def check_format(deadline: str) -> tuple[bool , str | datetime.datetime]:
    date_format = "%d-%m-%Y %H:%M:%S"

    try:                    
        date_object = datetime.datetime.strptime(deadline, date_format)
        return True, date_object.strftime(date_format)
    except ValueError:
        return False, "invalid format"

if __name__ == "__main__":

    #testing

    print(check_format("13-12-2026 13:54:43"))