import threading
import time

class FooEvent:
    def __init__(self):
        self.print2 = threading.Event()
        self.print3 = threading.Event()


    def first(self, printFirst: 'Callable[[], None]') -> None:
        
        # printFirst() outputs "first". Do not change or remove this line.
        printFirst()
        self.print2.set()


    def second(self, printSecond: 'Callable[[], None]') -> None:
            self.print2.wait()
            # printSecond() outputs "second". Do not change or remove this line.
            printSecond()
            self.print3.set()
            self.print2.clear()


    def third(self, printThird: 'Callable[[], None]') -> None:
            self.print3.wait()
            # printThird() outputs "third". Do not change or remove this line.
            printThird()
            self.print3.clear()


class Foo:
    def __init__(self):
        self.condition = threading.Condition()
        self.print2 = False
        self.print3 = False 
        


    def first(self, printFirst: 'Callable[[], None]') -> None:
        with self.condition:
            # printFirst() outputs "first". Do not change or remove this line.
            printFirst()
            self.print2 = True
            self.condition.notify_all()


    def second(self, printSecond: 'Callable[[], None]') -> None:
            with self.condition:
                self.condition.wait_for(lambda: self.print2)
                # printSecond() outputs "second". Do not change or remove this line.
                printSecond()
                self.print3 = True
                self.condition.notify_all()
            


    def third(self, printThird: 'Callable[[], None]') -> None:
            with self.condition:
                # printThird() outputs "third". Do not change or remove this line.
                self.condition.wait_for(lambda: self.print3)
                printThird()



class FooLock:
    def __init__(self):
        self.print2 = threading.Lock()
        self.print3 = threading.Lock()
        self.print2.acquire()
        self.print3.acquire()
        


    def first(self, printFirst: 'Callable[[], None]') -> None:
        
        # printFirst() outputs "first". Do not change or remove this line.
        printFirst()
        self.print2.release()


    def second(self, printSecond: 'Callable[[], None]') -> None:
            with self.print2:
                # printSecond() outputs "second". Do not change or remove this line.
                printSecond()
                self.print3.release()
            


    def third(self, printThird: 'Callable[[], None]') -> None:
            with self.print3:
                # printThird() outputs "third". Do not change or remove this line.
                printThird()
''' 
You need to send execution loop to sleep to avoid 'race condition'. 
Which mean, each thread trying to read/write the flag at same time. Also increases of the sleep time to 0.2 or 0.3 can cause 'Limit Time Execution Excedeed'
'''            


class FooWithOutPrimitives:
    def __init__(self):
        self.flag = 0


    def first(self, printFirst: 'Callable[[], None]') -> None:
        
        # printFirst() outputs "first". Do not change or remove this line.
        printFirst()
        self.flag+=1


    def second(self, printSecond: 'Callable[[], None]') -> None:
            while self.flag !=1:
              time.sleep(0.1)
            # printSecond() outputs "second". Do not change or remove this line.
            printSecond()
            self.flag+=1
            


    def third(self, printThird: 'Callable[[], None]') -> None:
            while self.flag !=2:
              time.sleep(0.1)
            # printThird() outputs "third". Do not change or remove this line.
            printThird()
            self.flag+=1