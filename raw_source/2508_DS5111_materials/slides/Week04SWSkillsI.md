# ![icon](./images/uva-icon-57x57.png) SOFTWARE SKILLS


| Working Efficiently With Software |
| :--: |
| Data Engineering |
| School of Data Science |
| University of Virginia |


# ![icon](./images/uva-icon-57x57.png) Announcements/Questions

    * Revisit README - Adjusting points for VM specification
    * How is everyone doing on the normalizer lab that's due Thursday?


# ![icon](./images/uva-icon-57x57.png) GIT Overview

* A `commit` is "save of all files updated" into one "pernament" bundle
* `commit`s are linked to each other in a "tree"

![git_branches](./images/gtpg_0101.png)

Note how the arrows point **BACKWARDS IN TIME**

# ![icon](./images/uva-icon-57x57.png) Layering effect

* Every commit has a full COPY of each new file.
* It is a LAYER on top of the previous set of files

  
# ![icon](./images/uva-icon-57x57.png) Analogy, Rock Climbing

![git_branches](./images/gtpg_0101_V.png)

* As you move 'upwards', you have anchors below you

## AVOID the `need` to stick with a bad path because it's too hard to start over



# Once committed, you OWN IT, even if you delete it later.

## **SUPER IMPORTANT NOT TO CHECK IN BIG DATA FILES** unless you have to

# ![icon](./images/uva-icon-57x57.png) Useful git command to know

What you'll run into when googling how to remove a commit
`git revert <commit hash>`

The above undoes a commit, but leaves the commits intact.

This procedure is one of many, that will actually remove, **remove** a commit.
* `git reset --soft HEAD~1`
* `git restore staged <filename>`
* `git push origin HEAD --force`

However, use it sparingly and only under dire circumstances, things can get messy very quickly.
  
# ![icon](./images/uva-icon-57x57.png) Our Ultimage Goal is EFFICIENCY

* Write code for your future self
* Eagleson’s Law and Cognitive Load
* Write code to ‘support’ notebooks
* Some good habits: asserts, logging, encapsulate
* Clarity is King



## This weeks lab:

* Write code to grab a single symbol's history
* Write code to handle the downloaded CSV and normalize it
* Organize code in folder
* lint it
* test it
* branch off and submit your work  


# ![icon](./images/uva-icon-57x57.png) Eagleson's Law:

# Any Code Of Your Own That You
# Haven't Looked At For Six Or More Months,
# Might As Well Have Been Written By Someone Else.


### This is the long term view



# ![icon](./images/uva-icon-57x57.png) Cognitive Load:

* Relates to the amount of information that working
memory can hold at one time
* This is the ‘in the moment view’

This size on load has effects, in all our activities...
* Military... why are strike teams between 6 to 10 people, battallions, divisions?
* Language... why is a typical sentence 5 to 10 words?  Ever read a 200 word sentence?

Effects on code:
* Dividing code into `sentences`, `paragraphs`... is analogous to `functions` and `packages`

# ![icon](./images/uva-icon-57x57.png) Write code as if you were ‘writing’

* Uniformity is key
* Common uses of syntax help decipher and debug
* For example, common to see x=True, in function def,
    - but not in a line of executing code.
    - The meaning changes...
* Linters are great for standardizing and organizing code
* Auto organize code for readability
* Some can warn on possible gothas, ( like using & versus and)


# ![icon](./images/uva-icon-57x57.png) Avoid single character names as in `for k,v in d`

# Searching for a variable is easier.

```python
for truck in lot:
    for basket in truck:
        for apple in basket:
            count += 1
```
As opposed to single character gives no hint of intent.
```python
for t in l:
    for b in t:
        for a in b:
            count += 1
```

# ![icon](./images/uva-icon-57x57.png) Use function names over comments

* A regex wrapped in a proper function name is
better for readability
* Cognitive load, remove the regex from visibility
* Comments means you have to think about *2* places for meaning
* Easier to test if you wrap in a function


# ![icon](./images/uva-icon-57x57.png) Asserts aren’t just small tests...

Unlike natural language, we have the ADVANTAGE of testing along the way...

* Documenting inputs and checking at the same time
* Asserting invariants (any condition that remains true/false)
* Documenting outputs and checking at the same time
* Reduce time debugging
* Challenge yourself to use comments as last resort

# ![icon](./images/uva-icon-57x57.png) Assert versus Exception


* An assert halts a program on failure.
* If you want to recover, use a try/except block with an Exception


# ![icon](./images/uva-icon-57x57.png) Use Logging to save time debugging

* Divide your output into
* High level status output
* Low level details
* Setting up logging is easy with python
* Use print for user feedback
* Use logging for developer feedback (you)
* You can always use `tail -f <logname>` to watch in real time
* You can have your ‘logs’ and ‘notebooks’ side by side!

# ![icon](./images/uva-icon-57x57.png) Encapsulation - Divide and conquer

* Reduce cognitive load by writing code in smaller
pieces
* Reuse code, keep your code *DRY* (Do not Repeat Yourself)
* Inner functions are great for local encapsulation


# ![icon](./images/uva-icon-57x57.png) Reading and Writing CSV

* CSV format is a common point of errors if not approached
right. Thus it is usually avoided by developers because
it’s appears to be unreliable format.
* CSV is a solid format IF you use the right functions to
parse and generate it. Do not edit by hand.
* It is a ubiquitous format for data
* It works great as a cheap UI for configuration
* Also great for generating reports

# Avoid the headaches, do not edit by hand

# ![icon](./images/uva-icon-57x57.png) Think of ‘supporting’ your Notebooks

“Import” tested code into your notebooks
* Focus on ‘shifting’ stable, tested code to ‘libraries’
* Import your libraries and use in notebooks
* Version control them in github
* Reusable
* !! linux/bash is available in your notebooks !!


# ![icon](./images/uva-icon-57x57.png) Decorators (in python, not the design pattern)

Create a `Wrapper` function to ...
* Log execution of functions (TODO: example of
getting called function)
* Call functions before and after the wrapped
function
* Catch exceptions


# ![icon](./images/uva-icon-57x57.png) This weeks lab

As mentioned, we'll write some code
* It doesn't have to be too complex, we're interested in the process and organization
* Tools focus will be on pylint and pytest
* This lab will mix/seque into OOP and Design Patterns
