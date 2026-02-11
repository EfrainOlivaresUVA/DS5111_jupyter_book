# DS 5111 Lab: Writing a csv cleaner/normalizer
The goal for this lab:
1. Create a branch for your work.
2. Copy over and run a script to install the headless browser
3. Copy over an updated requirements.txt
4. We'll run the makefile included in the scripts.
    - Update the virtual environment with packages we need for the download jobs.
    - Run preconfigured jobs to execute the downloads.
5. Write a short script with two functions to normalize data.
6. Then you'll create a PR to submit your work.

The branch create and writing the PR are bookend jobs that wrap around the content of the lab.  This will be your standard procedure for the upcoming labs where we create new branches.

The steps in the middle relate to building out our pipeline.

## Requirements
You should be done with lab 1, that is, having a running VM with github ready to go with youre repository.  You should also copy the shared repository for the class so you can copy the scripts and makefile.

## 1 Create new branch
These commands should be executed from the root of your github directory.
* Make sure all files are checked in and up to date.  Do a `git status`, github should say it's all up to date.
* Now execute `git checkout -b m02_normalizer`.
    - Please be sure to use this name for the branch.  Automation I'll run later will look for a branch by that name.
    - In a work setting, you'd have a format to follow, for example `<Team Name>-<ticket number>_description_of_changes`. So it's good to get used to following a naming pattern.  A lot of automation exists to autopopulate status of a bug/feature ticket by keying off the name of a branch in a shared repository.
* Now execute `git push`.  You will most likely get a message telling you the remote doesn't exist, (which is true since you just created the branch on your VM).  The message should give you some code to execute.  
```bash
fatal: The current branch m02_normalizer has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin m02_normalizer
```
* Copy and execute `git push --set-upstream origin m02_normalizer` (this creates the gitHUB corresponding branch)
* Now you can execute `git push`
* As a final check, go to the github web UI and select your branch from the pulldown.  (You need to refresh the browser for it to reach out and include your branch in the pull down)

# For the remainder of the lab you should be working in your new branch

# 2 copy and run the script to install the headless browser
* First, clone the shared repository to your VM with `git clone git@github.com:EfrainOlivaresUVA/2508_DS5111_materials.git`
* You'll want to copy the install script to your repository.  For me, starting from the root directory `/Home/ubuntu` that looked like `cp 2508_DS5111_materials/scripts/install_chrome_headless.sh 2508_DS5111_dpy8wq/scripts/`
* Now navigate to the location you copied the script to using `cd`
* You can inspect the contents using `nano`, `cat` or `vim`
* Then run the script with `bash install_chrome_headless.sh`
* If all went well, you should see some text near the bottom that says `<h1>Example Domain</h1>`.  This means it was able to download the html from example.com
* Now add the script to your repository
* Update your readme to include a mention of the script and how to run it, and how to know it worked.
* Finally, **update your `.gitignore` file and add `*.deb` in order to avoid pulling in the headless browser** file executable into your repository.

# 3 copy over the updated requirements.txt
* Given my repository name, the command looked like this for me `cp 2508_DS5111_materials/scripts/makefile 2508_DS5111_dpy8wq/`
* The requirements.txt file includes `beautifulsoup4`, `lxml` and `html5lib` which we'll need to parse the raw html file downloads.


# 4 copy and run the makefile from our shared repository.
* Just like the last section copy the makefile from the shared repository, (NB! the one under scripts directory, NOT the one at the root of that repository), to your own repository.  The makefile should replace the makefile in your root directory.
* The command looked like this for me: `cp 2508_DS5111_materials/scripts/makefile 2508_DS5111_dpy8wq/`
* Type `make` and you should see new jobs in the makefile you didn't have before.  Specifically, the ygainers.html and wsjgainers.html jobs.
* Then run `make update` to install the new packages from requirements.txt into your environment.
* Activate your virtual environment with `. env/bin/activate`
* Run `make wjsgainers.csv` and after a minute or two you should see a ygainers.csv file in your folder.
* If all went well and you didn't get any errors at the end, a `cat wsjgainers.csv` should show something like this:
```
,Unnamed: 0,Volume,Last,Chg,% Chg
0,QMMM Holdings Ltd. Cl A (QMMM),14.8M,207.0,195.73,1736.73
1,Epsium Enterprise Ltd. (EPSM),665.3K,138.0,111.02,411.49
2,CaliberCos Inc. (CWD),133.4M,9.11,6.96,323.72
3,Kindly MD Inc. (NAKA),15.9M,8.08,3.52,77.19
4,Pitanium Ltd. (PTNM),26.8M,4.53,1.79,65.33
```

# 4.1 Run the makefile job for ygainers.csv
* You should be able to run the second job too, `make ygainers.csv` and get a csv from yahoo
* Now that you've run the jobs, you'll notice you have html and csv files showing up in your root directory.  **Update the .gitignore file** so that these don't get pulled into your branch.


# 5. Write a short python script to normalize the data
In this section, you can work however you want.  You can work on the VM via nano, or copy the sample output from the csv sheets so you have a local csv in your machine.  Then you can use the github interface to add your script.  Just make sure to test it when you're done.

About the script:  The goal is to create a script with two functions, `normalize_yahoo`, and `normalize_wsj`.  Both functions should take the path to the csv files and return a csv with information in normalized form.  For the normalized form we'll use this:
```
symbol,company_name,price,change,perc_change,volume
PTNM,Pitanium Ltd.,7.93,3.40,75.06,14.1M
...
```

While you normalize the data you might find this helpful... I wrote a short test script to get the price for yahoo and the symbol for wsj.   This should get you started.  If you get stuck please bring that up in the Teams chat and we can share snippets as a class.  Again, the script is not our end goal so it's ok if we share snippets.  **However** It **is** still important to do your own work because we'll be using this code to run some other automation, (linter, tests), later on so it will help if you are familiar with the code.

```python
import pandas


# The Price column in ygainers has the price in a longer string that looks like
# price amount_difference (percentage_difference)
# You need to parse the string to isolate the price
df = pandas.read_csv('ygainers.csv')

print(df[['Price']].head())

df['price'] = df['Price'].apply(lambda x: str(x).split()[0])

print(df[['Price', 'price']].head())


# The wjs version will have the symbol embedded in a longer string
# It usually looks like this "QMMM Holdings Ltd. Cl A (QMMM)"
# this rege can help extract it.

rex = r'\(([A-Z]+)\)$'
import re
df = pandas.read_csv('wsjgainers.csv')
print(df.columns)
print(df[['Unnamed: 0']].head())

df['symbol'] = df['Unnamed: 0'].apply(lambda x: re.findall(rex, x)[0])

print(df[['Unnamed: 0', 'symbol']].head())
```

Once your normalizer functions are working you should not be able to tell which source the data came from, (at least not by the formatting).

Save the script/file in a directory called bin/ and check in your work.

# 6 Write a PR
When you're done, submit the assignment and include a link to your PR!  Please review what we talked about in class.  Your PR should have adequate descriptions, commit messages, link to the this lab, description, and mention of how you tested things.

## Grading: 10 pts
