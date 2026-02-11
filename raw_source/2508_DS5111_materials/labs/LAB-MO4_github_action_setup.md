# LAB-5: Setting up your tests to run in Github Actions 
In this weeks lab we will take the test automation we created with pytest/pylint and the makefile
and allow a Github Workflow to run it in demand.


## Set up a quick github workflow to run our linter and tests
* In the first part, we'll take the shortest path to get a workflow running.
* In the second part, we will add a badge to demostrate your tests are passing.
 

## Procedure:
**IMPORTANT!**
Please merge your existing branches to main, then create a new branch.
* Use the name **`mo4_github_actions_setup`**
* Then proceed with the following steps

### Step 1 Creating github workflow directory and yaml file
Chapter 4 [Learning Github Actions, Brent Laster](https://learning.oreilly.com/library/view/learning-github-actions/9781098131067/) also focuses on this and has other variations.

* Create a directory `.github/workflows`, this is the default location where 
Github Actions will look for a `yaml` or `yml` file with instructions.
* Create  file `.githhub/workflows/validations.yml`  and put this content in it
```
name: Feature Validation

on:
  push:
  workflow_dispatch:

jobs:
  build:

    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.12"]

    steps:
      - uses: actions/checkout@v4
      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python-version }}
      - name: Install dependencies
        run: |
          make update
      - name: Test with pytest
        run: |
          make test
```

Alternitavely, that part of the yaml can also be written out specifically:
```yaml
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python-version }}
      - name: Install dependencies
        run: |
          python3 -m venv env
          source env/bin/activate; pip install --upgrade pip; pip install -r requirements.txt
      - name: Test with pytest
        run: |
          pytest -vvx tests
```
- Go ahead at this time and check in all your code and push to the branch you 
are working in. Look up the docs here: 
https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-ac
tions to learn more about github actions.

- Now go to your repository page in github, look in the options in the top 
menu. You will see `Code`, `Pull Requests` and then -> `Actions`. Click on that.

- If all went well, you should see an action triggered and running your `make 
env`, and `make tests` jobs. Explore a bit, dig into the output.
You should eventually be able the output for your tests.
- If you don't see that and get stuck… let me know, we want to get everyone to 
this point soon so we can add more tests.


# **SUPER IMPORTANT**
When you add a workflow yaml to git, GitHub will detect it and try to run it.  Assuming it's in the right place etc.

However, there is a fine point to remember.  By default, a workflow must exist in the main branch as well as in the feature branches.
We, just started the automation of a github workflow from a branch, so... how does it run?  One workaround is the use of `push:`
as an event.  This overrides the default and allows you to run your workflow in a branch, despite it not existing in main.
It is cumbersome though for some workflows to always run on push, wasting resources if there's multi or large machines involved.  Once you
get your workflow running, remove the `push:` event, and simply use the button in the UI.

## Step 2: Adding tests for OS/python and adding another version of python to github actions.
* Follow the procedure in your reading, (at the end of the required reading), and add
a badge to your repository's README.
* Execute a `pip list` on your local machine and get the versions of your python packages.  Now
add them to your requirements.txt.
* Add a test to check the OS and fails if the OS is not linux
* Add a test to check version of python and fail if it is not one of the desired version, (3.12, 3.13).
* In the yaml for your github workflow, add the second version of python, 3.13.  (in the matrix: python_version section)

## Prepare for merge
Once all the above is running, fill out the pull request title and description.  Submit your **pull request link**, not your branch link.

## You know you're done when
* You are on branch **`mo4_github_actions_setup`**
* You are able to trigger your github action via the web UI.
* There are two new tests, one for the OS and one for the python versions allowed.
* When you trigger your github action via the UI you see results for running 2 versions of python, 3.12 and 3.13
* When you trigger your github action via the UI you see results for your tests
* When you trigger your github action via the UI you see results for your linter
* Your requirements.txt file now includes all the versions for the packages we included originally. (Note, you do NOT include ALL the packages from `pip list`.  You only need to version the ones we started with)


# Grading
10 point base, minus 1 point for any of the points missed in `You know when you're done` section.














