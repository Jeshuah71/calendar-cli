#!/usr/bin/env python3
import argparse
import calendar
from datetime import datetime

def show_calendar(month, year):
    cal = calendar.TextCalendar(firstweekday=0)  # 0 = Monday
    text = cal.formatmonth(year, month)
    print(f"\n📅 Calendar for {calendar.month_name[month]} {year}\n")
    print(text)

def main():
    parser = argparse.ArgumentParser(
        prog='calendar-cli',
        description='Generate a monthly calendar in the terminal.'
    )
    parser.add_argument('-m', '--month', type=int, help='Month (1-12)')
    parser.add_argument('-y', '--year', type=int, help='Year (e.g. 2025)')

    args = parser.parse_args()
    today = datetime.now()
    month = args.month if args.month else today.month
    year = args.year if args.year else today.year

    if month < 1 or month > 12:
        print("❗ Month must be between 1 and 12.")
        return

    show_calendar(month, year)

if __name__ == '__main__':
    main()
