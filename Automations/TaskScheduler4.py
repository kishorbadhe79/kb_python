import schedule  # -------- PIP install schedule or scheduled
import datetime
import time

def Display():
    print("Jay Ganesh...")

def main():
    print("Inside Task Scheduler : ", datetime.datetime.now())
   # Display()

    schedule.every(5).seconds.do(Display)

    while True:
        schedule.run_pending()
        time.sleep(2)

if __name__ == "__main__":
    main()