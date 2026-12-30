import schedule  # -------- PIP install schedule or scheduled
import datetime
import time

def Display():
    print("Jay Ganesh...")

def main():
    print("Inside Task Schedular : ", datetime.datetime.now())
   # Display()

    schedule.every(5).seconds.do(Display)

    # need to wait here 
    
if __name__ == "__main__":
    main()