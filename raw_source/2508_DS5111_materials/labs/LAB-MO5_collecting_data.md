# LAB M05 - Collecting Data
In this lab you will set up a cron job to automatically collect data over Reading Days.
You'll use a standard tool in linux, the cronjob, which will call your code three times a day for a week.
The data you collect (around 15 csv files) will be the RAW data for your project.

In the following labs, you will load this data to Snowflake and process them with SQL.
You'll also be able to use python to process the RAW data to generate intermediate tables to store in Snowflake.
Finally, you'll process the intermediate data for final results.
We'll talk some more about these steps later on, for now we will focus on a simple task of setting up recurring data collection.

## What you'll need
* At the very least you need your makefile jobs working to download and generate data for both yahoo and wsj.

## At the end of this module you should have:
* A new makefile job that downloads data but with a timestamp in the file name.
* A cron job that will run the makefile jobs for yahoo and wjs (with the new datestamp).  It will run it Monday - Friday three times a day.
We will test the cron job this week, but we'll comment it out.  Then we'll uncomment it during Reading Days week.

## BEFORE YOU BEGIN:
**NB:**  The instructions here may seem choppy or spotty.  This is intended to supplement the video with details.  Please give this a read, 
then watch the video and follow along.

* Please create a new branch just for this work, `mo5_data_collection`.  Please use that name for the branch.
* You can create this branch off of your existing work.  In other words, from your `mo4_` branch. We'll daisy chain the work.


## How to do it
Before going any further, you'll need to set your server to recognize EST time.  If you type `date` you will notice it reports GMT, or UTC time.
This is the timezone that runs through London England and is recognized to be the 'official' reference time.
However, we want the server to use East Coast Standard time so that there is no confusion on the cron jobs.

You can set the timezone with `sudo timedatectl set-timezone America/New_York`.  After that, if you execute 'date' you'll see the time in EST.


Copy your ygainers.csv and wsjgainers.csv makefile jobs and name them **ygainers_tstamp and wsjgainers_tstamp** in your makefile.  We'll use
those to modify and add the timestamp logic.

Crontab is/should already be installed on your linux box.
At it's most basic, you can think of the feature as an always on app running in the background.
This app checks a special file `crontab` and reads entries in it every minute.
You start a line in the crontab with special notation to indicate a recurring time.
Then the app will execute the command following the time notation.

The time set up has 5 fields:
```
*    *    *    *    *
┬    ┬    ┬    ┬    ┬
│    │    │    │    └─  Weekday  (0=Sun .. 6=Sat)
│    │    │    └──────  Month    (1..12)
│    │    └───────────  Day      (1..31)
│    └────────────────  Hour     (0..23)
└─────────────────────  Minute   (0..59)
```

In place of the `*` we can also use
| operator | meaning                    |
| --       | --                         |
| *	       | all values                 |
| ,	       | separate individual values |
| -	       | a range of values          |
| /        | divide a value into steps  |

You'll notice the smallest sized field, (left most), is minutes.  So the highest frequency you can get is "every minute".
This would be `* * * * *`.  I.e. Every minute of every hour of every day of every month...
Here are some examples I picked up off the web:
```
0 * * * *	      # every hour
*/15 * * * *	  # every 15 mins
0 */2 * * *	    # every 2 hours
0 18 * * 1-6	  # every week Mon-Sat at 6pm
10 2 * * 6,7	  # every Sat and Sun on 2:10am
0 0 * * 0	      # every Sunday midnight
```

You can find more about the notation in the linux reading resources.

The thing to note here is you can select specific days.  So your first task is to find the cron notation to run:

* Every weekday, i.e. Monday thru Friday (stock markets are not open on weekdays, at least regular hours).
* Three times a day, at 9:31am EST, at 12:30pm EST and at 4:01 EST

The notation with a job would look like:
```
*/15 * * * * python /home/ubuntu/my_script.py
```
That would run `python /home/ubuntu/my_script.py` every 15 minutes.  The command just follows the time notation.

**Copy your cronjobs into a file at your root called `data-collection-cron-jobs.sh` so I can see them in the repo without logging onto your VM.**


## Add a cron job for each of your gainers
So now you should have the notation to run your ygainers or wsjgainers commands from crontab.
The timestamp part is important because that way the csv generated won't overwrite.

Use this little snippet of bash to generate the timestamp `$(date +"%Y%m%d_%H%M%S")`.  It's use will be clearer from the video.  In fact the 
complete line we'll add is <pre>mv wsjgainers.csv wsjgainers_\`date +"%Y%m%d_%H%M%S"\`.csv</pre>

You will also need a makefile job to remove downloaded files so they don't accumulate (remove any files that are not part of data collection).

Also, you will need to clear the html and csv generated after data collection since you want to make sure your jobs execute.
In other words, if you delegate to make, and make sees files exist for the jobs it won't run.

Set this up over Reading Days and you should have 15 files at the end of the week.  Some jobs may fail, that's ok, you should get most.

## How to edit the crontab
* `crontab -e` edits the crontab
* `crontab -l` lists the jobs

## Notes:
The crontab file works similarly than the makefile, in the sense that one sigle line is it's own 'shell'.
In other words, your full command has to fit in one line.

The crontab will not start in the location of your repository, so you will need to `cd` to where you want to execute from first.

Since the crontab starts from it's own location and does not enter your virtual environment, you'll have to add that.
You can either do it in the crontab, OR have your makefile do it.

## What you'll turn in
* Create a pull request and submit the **URL of the pull request**.

## You'll know when you're done when:
* You test your cron jobs on a short time interval (say `*/5 * * * *`, every 5 minutes) and you see new files with html and csv content. 
* There should be two cron jobs, one for yahoo and one for wsj.

## POINTS:
* 1: properly named github branch
* 1: properly filled out pull request
* 1: new yahoo makefile job working with timestamp properly called **ygainers_tstamp**
* 1: new wsj makefile job working with timestamp properly called **wsjgainers_tstamp**
* 1: a new makefile job that removes html and csv files that are not final files for data collection.
* 1: saved file with cron jobs, **`data-collection-cron-jobs.sh`**.  There should be **6** cron jobs (see video)
* 1: saved cron job file contains exactly what you have in your cron for calling ygainers_tstamp
* 1: saved cron job file contains exactly what you have in your cron for calling wsjgainers_tstamp
* 2: points for attempting the lab
10 points total
