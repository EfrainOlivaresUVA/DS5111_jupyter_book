# ![image][UVAICON] Software and Automation Skills
[UVAICON]: images/uva-icon-57x57.png

|  |
| :--: |
| Data Engineering |
| School of Data Science |
| University of Virginia |

# ![icon][UVAICON] Announcements/Questions

* Welcome back!
* This week I'll add two labs.
    - Check in your data that was collected over Reading Days
    - Design Patterns Lab
* There will also be two quizzes
    - One regarding a light reading assignment on Design Patterns
    - Second a new quiz, which will involved examining the code resulting from the Design Patterns Lab

The subject of OOP/Design Patterns is simple on the surface, but it really takes some hands on playing with code to really see how it works and why it's an advantage.  Thus the interconnected labs/quizzes

Then after that we'll continue to DBT, installing it and pushing our data via the tool to Snowflake.


## Questions?
# ![icon][UVAICON] This weeks lecture
* Refactoring
* Design Patterns
* OOP

## REFACTORING (overview)
* Quick overview of putting it all together for refactoring (LAB will focus on this)
    - Including linter and python versions
 
## DESIGN PATTERNS 
* What are they
* Some examples
* We'll use a design pattern to refactor our gainers code.
  


## Questions?
# ![icon][UVAICON] Linting


# ![icon][UVAICON] Refactoring

## REFACTORING
The practice of reviewing editing code **WITHOUT** changing behaviour

Should be done periodically as part of engineering cycle:
* make it run
* make it right
* make it light

**This cycle is made possible because of.... automated tests**

# ![icon][UVAICON] This weeks lab

## Combine tools and practices for refactoring
* tests
* linter
* git checkins to keep FORWARD motion
* makefile for automation local code
* workflow for checking different versions of python

Note also, that we'll run our code in multiple versions of Python.
## A LOT of bugs come in via version conflicts

# ![icon][UVAICON] Design Patterns: In SW Eng 

## Design Patterns book and "GoF"
* [Elements of Reusable Object-Oriented Software](https://www.amazon.com/Design-Patterns-Elements-Reusable-Object-Oriented/dp/0201633612/ref=sr_1_2?crid=1TLEU3V5Q8N6L&dib=eyJ2IjoiMSJ9.mTRaTOPYqsPcUsGD8aznte8IMQZZiYjv7_Xwyyi1iS1e3pMr5B1lRIQbQQnfxyaU6oenbGuFExxxQadmnE6VmxNoJFeNxnaGIXzla_3hfuqD9JVmS45BlxftfhLBvYM5fsPwAEApT0XjB-ZB2ALoiYPkJpU1y9J-FnR0e7CK5OpUtqFzS6oPMoXPJql_3O48mOzrRptaV-8S97G-5diP01aQBLXaSI7_7Q2QZqTbRgQ.aoeDhKOssvVpnqpI9FNqmJdVttPVwNHRi7tYgV02NE8&dib_tag=se&keywords=design+patterns&qid=1720230242&sprefix=design+pattern%2Caps%2C183&sr=8-2)
    - Gamma
    - Helm
    - Johnson
    - Vlissides

GoF => Gang of Four

# ![icon][UVAICON] Design Patterns: What they are NOT

# Design Patterns are NOT
* Object Oriented Design
* Reusable 'chunks of code'
* Software inheritance
* An original concept of Software Engineering


# ![icon][UVAICON] Design Patterns: Origins

* [Timeles Way of Building](https://www.amazon.com/gp/product/0195024028/ref=ewc_pr_img_1?smid=ATVPDKIKX0DER&psc=1)

* [Wikipedia: Design Pattern](https://en.wikipedia.org/wiki/Design_pattern#:~:text=A%20design%20pattern%20is%20the,other%20disciplines%2C%20particularly%20software%20engineering.)
    - A design pattern is the re-usable form of a solution to a design problem. 



# ![icon][UVAICON] Design Patterns: An Example From Biology

* Counter Example: Why do all Birds have wings?
    - This is inheritance
    - Yes, a solition is re-used but in same domain, so technically ... maybe

* Why do Birds and Bats have wings?!
    - Birds and Bats have ancestors with no wings
    - They don't mate, which rules out inheritance

So... taking a closer look
* The ancestors of Birds and Bats encountered similar 'forces'
* Evolution reacted by providing a solution
    - shaped by the forces


# ![icon][UVAICON] Design Patterns: A Documented force-solution set

* Document the context
    - hostile ground
    - need to stay in isolation for safety but get nourishment at distance 

* Document the forces
    - cover distance without touching ground
    - shape limbs to leverage aerodynacs

Solution: Wings

That is a Design Pattern 


# ![icon][UVAICON] Design Patterns: Are not 'Literal'

A Design Pattern is **not** LITERAL
* You can't "paste" batwings on a bird or viceversa
* There are many ways to implement wings
    - Flying squirrels for example

Back to the Technical side
* They are **not** intended for 'cut & paste'
* Can be implemented with or without OOP
* Don't apply to a specific language (implementations, yes, but not the pattern)
    - [python implementations](https://www.amazon.com/s?k=design+patterns+in+python&i=stripbooks&crid=3KLR82JZH53F5&sprefix=design+patterns+in+python%2Cstripbooks%2C178&ref=nb_sb_noss_2)
    - [javascript](https://www.amazon.com/s?k=design+patterns+in+javascript&i=stripbooks&crid=2SI0DSLR0BLC4&sprefix=design+patterns+in+javascript%2Cstripbooks%2C174&ref=nb_sb_noss_1)
    - [ruby](https://www.amazon.com/s?k=design+patterns+in+ruby&i=stripbooks&crid=SBS5SMSZTGYR&sprefix=design+patterns+in+ruby%2Cstripbooks%2C172&ref=nb_sb_noss_1)
    - golang, java, nodejs etc etc


# ![icon][UVAICON] Design Patterns: Gang of Four foundation

Most if not all of these books refine the patterns in GoF
* [23 Original patterns from foundational book](https://www.amazon.com/Design-Patterns-Elements-Reusable-Object-Oriented/dp/0201633612/ref=sr_1_1?crid=1BH2YEDK7XTH&dib=eyJ2IjoiMSJ9.yI8BkTYntjHysk8RF1dYTW6IvmMwVSp8t8h_Cs5aen2GCsAJr63Bn67ys6zjG9cOHm8vtd8L18_N5nbN_9mAnGaP9SXnwzXfnTBjLKKXkadjjuLsX5scO4sntJVZ-dQ-dZ_V_7FCp5sd6lglPLGAJnutmBIZPYALypTD4UDsJzlFFS9DADLpC7ratlg_lEDlPdNF3XTrBb4Ie6NMhAiItxKK7SrNhYR9oV3u-dzzpjw.Yo_wKyn-wBLWLF7UnmouwLIyY47_Mcyo9h1Of3ROYfc&dib_tag=se&keywords=design+patterns+elements+of+reusable+object-oriented+software&qid=1720565507&sprefix=design+patterns%2Caps%2C242&sr=8-1)
![image](https://m.media-amazon.com/images/I/81gtKoapHFL._SL1500_.jpg)

# ![icon][UVAICON] Design Patterns: Close up on some Patterns

* Proxy

# ![icon][UVAICON] PROXY
When you need an object to "negotiate" as an intermediary

Use Cases:
* Loading LOTS of images on a web page
* Answering API calls
* **Accessing a database**

proxy_sample.py
```python
__author__ = 'Chetan'
"""
Learning Python Design Patterns Second Edition (Packt Publishing)
Chapter 2: Classical Singleton Design Pattern
"""
class Actor(object):
    
    def __init__(self):
        self.isBusy = False
    
    def occupied(self):
        self.isBusy = True
        print(type(self).__name__ , "is occupied with current movie")
    
    def available(self):
        self.isBusy = False
        print(type(self).__name__ , "is free for the movie")
    
    def getStatus(self):
        return self.isBusy

class Agent(object):
    
    def __init__(self):
        self.principal = None
    
    def work(self):
        self.actor = Actor()
        if self.actor.getStatus():
            self.actor.occupied()
        else:
            self.actor.available()


if __name__ == '__main__':
    r = Agent()
    r.work()
```

# ![icon][UVAICON] SINGLETON
When you need to make sure you have ONLY ONE of an object

Use Cases:
* **Accessing a database**

### NB: Don't initialize outside of a function in a package!!

classical_singleton.py
```python
__author__ = 'Chetan'
"""
Learning Python Design Patterns Second Edition (Packt Publishing)
Chapter 2: Classical Singleton Design Pattern
"""

class Singleton(object):
     
    def __new__(cls):
       if not hasattr(cls, 'instance'):
         cls.instance = super(Singleton, cls).__new__(cls)
       return cls.instance

s = Singleton()
print("Object created", s)

s1 = Singleton()
print("Object created", s1)
```

# ![icon][UVAICON] STRATEGY
When you need to vary the algorithm

Use Cases:
* **Classify same data, different algoriithms**

strategy.py
```python
"""
Mastering Python Design Patterns Second Edition
Chapter 13: Strategy Pattern
"""
import time

def pairs(seq): 
    n = len(seq) 
    for i in range(n): 
        yield seq[i], seq[(i + 1) % n] 

SLOW = 3                        # in seconds 
LIMIT = 5                       # in characters 
WARNING = 'too bad, you picked the slow algorithm :(' 
 
def allUniqueSort(s):
   if len(s) > LIMIT: 
       print(WARNING) 
       time.sleep(SLOW) 
   srtStr = sorted(s) 
   for (c1, c2) in pairs(srtStr): 
       if c1 == c2: 
           return False 
   return True 

def allUniqueSet(s): 
    if len(s) < LIMIT: 
        print(WARNING) 
        time.sleep(SLOW) 
     
    return True if len(set(s)) == len(s) else False
    
def allUnique(word, strategy):    
    return strategy(word) 

def main(): 

    WORD_IN_DESC = 'Insert word (type quit to exit)> '
    STRAT_IN_DESC = 'Choose strategy: [1] Use a set, [2] Sort and pair> '

    while True: 
        word = None 
        while not word: 
            word = input(WORD_IN_DESC) 
 
            if word == 'quit': 
                print('bye') 
                return 
 
            strategy_picked = None 
            strategies = { '1': allUniqueSet, '2': allUniqueSort } 
            while strategy_picked not in strategies.keys(): 
                strategy_picked = input(STRAT_IN_DESC)
 
                try: 
                    strategy = strategies[strategy_picked] 
                    result = allUnique(word, strategy)
                    print(f'allUnique({word}): {result}') 
                except KeyError as err: 
                    print(f'Incorrect option: {strategy_picked}') 

if __name__ == "__main__":
    main()
```
# ![icon][UVAICON] TEMPLATE
When you need to run the same steps to process similar objects

Use Cases:
* **Classify using same algorithm, different data INVERSE OF STRATEGY**

template_simple.py
```python
__author__ = 'Chetan'
"""
Learning Python Design Patterns Second Edition (Packt Publishing)
Chapter 8 Template Pattern
"""

from abc import ABCMeta, abstractmethod

class AbstractClass(metaclass=ABCMeta):
    def __init__(self):
        pass

    @abstractmethod
    def operation1(self):
        pass

    @abstractmethod
    def operation2(self):
        pass

    def template_method(self):
        print("Defining the Algorithm. Operation1 follows Operation2")
        self.operation2()
        self.operation1()


class ConcreteClass(AbstractClass):

    def operation1(self):
        print("My Concrete Operation1")

    def operation2(self):
        print("Operation 2 remains same")


class Client:
    def main(self):
        self.concreate = ConcreteClass()
        self.concreate.template_method()

client = Client()
client.main()
```

# ![icon][UVAICON] FACTORY
When you need to create sets of related objects

Use Cases:
* Replace production resources with 'stand ins'
* data cleaning/prep goes with specific algorityms
    - lemmatizing? or just counting words for example
  
simple_factory.py
```python
__author__ = 'Chetan'
"""
Learning Python Design Patterns Second Edition (Packt Publishing)
Chapter 3 Simple Factory Pattern
"""

from abc import ABCMeta, abstractmethod

class Animal(metaclass = ABCMeta):
    
    @abstractmethod
    def do_say(self):
        pass

class Dog(Animal):
    
    def do_say(self):
        print("Bhow Bhow!!")

class Cat(Animal):
    
    def do_say(self):
        print("Meow Meow!!")


## forest factory defined
class ForestFactory(object):
    def make_sound(self, object_type):
        return eval(object_type)().do_say()

## client code
if __name__ == '__main__':
    ff = ForestFactory()
    animal = input("Which animal should make_sound Dog or Cat?")
    ff.make_sound(animal)
```

* Factory: Create a set of related classes 18


## Images
* https://miro.medium.com/v2/resize:fit:1200/1*5Puwe48oWOTwuCqfEfnvIQ.jpeg
* https://miro.medium.com/v2/1*UifCN_BcX3KQAVRKfTHAjQ.jpeg
* https://www.patternlanguage.com/img/bookstore/cover-pattern.jpg
* https://media.springernature.com/lw685/springer-static/image/art%3A10.1007%2Fs00004-020-00515-y/MediaObjects/4_2020_515_Fig7_HTML.png