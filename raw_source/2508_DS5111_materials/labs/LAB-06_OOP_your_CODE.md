# LAB 06: Object Orienting Your Code
This week we will take our html download, create csv, and normalization functions and reorganize them into an OOP set of classes.
This will lay the groundwork to apply a design pattern to them in the next lab.  This and the next lab on Design Patterns should
really be thought of as one lab spread over two weeks. 

This first week we create the set of OOP classes, and then in the next lab we'll use those classes to create one controlling script
which is agnostic as to what type of data we download.  We'll then add a third source.  But for this lab we'll just focus on the
OOP organization of our existing functions.

Please create a new branch from **your existing branch**, (daisy chain the branches), named **`mo6_object_oriented_code`**

## 1.  Creating a base class interface.
This class will dictate how we will interact with our small atomic action like downloading, csv create and normalizing.
* Create a new directory from the root of your repository at `bin/gainers`
* Create a new file in that directory called `base.py`
* We'll add the following code to start our interface:
```python
from abc import ABC, abstractmethod
class GainerBase:
    def __init__(self):
        pass

    @abstractmethod
    def download_html(self):
        pass

    @abstractmethod
    def extract_csv(self):
        pass

    @abstractmethod
    def normalize_data(self):
        pass
```
* Next you'll create two more file templates that will use this base class and impement the functions.  The code template is below.
**NB:!** make sure to replace `<WHICH>` with `Yahoo` and `WSJ` respectively.  One file will be `yahoo.py`, the other `wsj.py`
```python
from base import GainerBase

class Gainer<WHICH>(GainerBase):
    def __init__(self):
        pass

    def download_html(self):
        print("<WHICH> html download")

    def extract_csv(self):
        print("<WHICH> csv create")

    def normalize_data(self):
        print("<WHICH> normalize csv")


if __name__=="__main__":
    import sys
    assert len(sys.argv) == 2, "Please pass in one of 'html', 'csv', 'normalize'"
    function = sys.argv[1]
    valid_functions = ['html', 'csv', 'normalize']
    assert function in valid_functions, f"Expected one of {valid_functions} but got {function}"

    gainer = Gainer<WHICH>()

    if function == 'html':
        gainer.download_html()
    elif function == 'csv':
        gainer.extract_csv()
    elif function == 'normalize':
        gainer.normalize_data()
```
* At this point your directory structure looks like
```
bin/
    ├── gainers/
        ├── base.py
        ├── wsj.py
        └── yahoo.py
```
* Activate your virtual environment and run `python yahoo.py` and `python wsj.py`.  You should see the appropriate messages echoed.

## 2 Copy the html download from makefile into the subclasses
* You'll need to import the os module at the top of your subclass files:
```python
import os
```
* This is a working example of how the yahoo download function looks like:
```python
    def download_html(self):
        print("yahoo html download")
        os.system("sudo google-chrome-stable --headless --disable-gpu --dump-dom --no-sandbox --timeout=5000 'https://finance.yahoo.com/markets/stocks/gainers/?start=0&count=200' > ygainers.html")
```

## 3 Copy the csv create from makefile into the subclasses
* You'll need to import pandas to your submodules
```python
import pandas as pd
```
* This is a working example of moving over the csv creation code from makefile to the yahoo subclass
```python
    def extract_csv(self):
        print("yahoo csv create")
        raw = pd.read_html('ygainers.html')
        raw[0].to_csv('ygainers.csv')
```

## 4 Copy your normalizer code into the subclasses
At this point  you should be able to copy/move your normalizer code to the subclasses.

## 5 Test the end to end for the classes to make sure they work as expected.
Now run your classes and verify that each of the steps works.  **Remember to remove the html file if you rerun while testing**

The manual testing here includes these commands:
* `python bin/gainers/yahoo.py html`
* `python bin/gainers/yahoo.py csv`
* `python bin/gainers/yahoo.py normalize`
* `python bin/gainers/wjs.py html`
* `python bin/gainers/wjs.py csv`
* `python bin/gainers/wjs.py normalize`

# 6 Convert the test for normalizer to apply to your subclasses
In this step, add a new test, basically refitting your test for normalizer to apply to your subclass of yahoo and wjs.

# 7 Remove the existing normalizer
Finally, now that we've OOPd the code and we have a test running, remove the original normalizer functions and it's tests.


At this point, check in your code and create a Pull Request

## Points
* 1 for the base class
* 1 for the yahoo subclass
* 1 for the wsj subclass
* 1 for working code using `python yahoo.py`
* 1 for working code using `python wsj.py`
* 1 for correctly named files and directory structure
* 1 for correctly named github branch `mo6_object_oriented_code`
* 1 for removing original normalizer functions and their test
* 1 for including a test of the normalizer (only).  (You don't need to test the html and csv creation)
* 1 for properly filled out PR

Total: 10 points
