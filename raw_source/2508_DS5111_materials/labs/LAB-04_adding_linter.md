# Setting up a linter and tests for your code
In this lab we will set up pylint and pytest and apply those to our code. We'll set up a job
in our makefile so we can cycle fast.  Our goal will be to get as best a score out of 10
from the linter and get some initial passing tests. 


# 1 Installing pylint and setting up config
You should have your virtual environment activated for this part.
* Add pylint to your requirements.txt.  (I think we already did previously, but add if
you don't see it add it now)
* Go ahead and run an update to make sure the requirements.txt is pip installed
* If you now activate your virtual environment you should have the pylint command, (just
as you have the pytest command)

## 1.1 Setting up pylint config
You can find the documentation for pylint here -> 
[pylint readthedocsLinks](https://pylint.readthedocs.io/en/latest/tutorial.html).

You should be able to just run it directly on the new file, for example 
`pylint bin/sample_code.py`. If you see a list of errors including
things like indentation, then it's working!

From the root of your repository, (in the same directory as
your makefile), run `pylint --generate-rcfile >> pylintrc`. This creates a config
file that will be read by pylint (it will look for this in your current
directory first, then in HOME etc).

If you run the pylint command again on your
file it should now be using the config file.  To test that your config is
actually being used, open the pylintrc file and search for `indent-string='    '`.
That should have 4 spaces in the string on the right of the = sign. Change that
to two spaces and run again. You should see a change in the error log depending on
the number of spaces.  Of course, this is not what we want, so set it back to 4 spaces,
we just wanted to be sure pylint is using it.

Make a new job in your makefile, `lint:` so you can
just re-execute that to lint your file. Remember to activate the virtual
environment first, just like we did before for the tests.  `make lint` should now
run the linter on your code base.

## Getting the code up snuff
After running the test/lint jobs, at the bottom of the pylint output you should see something like

```
------------------------------------------------------------------ Your code has
been rated at 2.86/10 (previous run: 3.57/10, -0.71)
```

# 2 Setting up pytest

Similarly as we did with pylint:
* Add pytest to your requirements.txt file.  Then execute `make update`.
* Create a `tests` directory and in that folder create a `test_<your module name here>.py`.
* At the top of the file add the following lines:
```python
import sys
sys.path.append('.')
```
* Now import your module giving the path from the root of the repository, for example `import bin.<my module>`
* Pytest will look for functions beggining with `test_`, so add a function like:
```python
 def test_<my module>():
    # your code goes here
    assert <some condition>
```
* If all went well, you should now be able to run `pytest -vv tests` and see your tests run.
* Add a make job called `test:` so you can simply run `make test`
* Finally, link the linter job you had before so `make test` runs the linter first.


# 3 The goal: Using linter, tests and github in parallel to keep your coding `on rails`
Now that you have a linter and a place to test your code we are going to set up some general tests, like checking
for our OS version and python version.  In the next lab, we'll use the linter and test setup to refactor our code
and then plug it into github's automation via Github Actions.


# Goals for this lab: You'll know you're done with this lab when
* You have a running `make lint` job that runs on your code and returns a quality score.
    - Note that you probably won't be able to get a 10/10, I believe we'll need to fiddle with the config.  However, get as close as you can and we can talk in class as to what people found was blocking the 10.
* You have a running `make test` job that runs some very general tests.  We'll get to write tests for your code in the next session.
* The tests implemented should be:
    - test_python_version
    - test_os
* You have a single job `make linttest` which runs both the lint and test job in sequence.



Links to documentation:
* pylint: https://pylint.readthedocs.io/en/latest/user_guide/checkers/features.html in
pylint so you can make sense of the feedback.
* pytest: https://docs.pytest.org/en/stable/contents.html



## POINTS 10
You should have
* All your tests be GREEN
* Your linter at 10/10

