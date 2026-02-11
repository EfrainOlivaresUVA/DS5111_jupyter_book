# Sample Report
NB: This is an outline.  You could write your report in jupyter, or any other medium as long as you can convert to pdf in the end.


## Project description:
<one or two sentences describing the purpose of the report>

<A numbered section where each line item contains the answers to the data collected.  For example: 

* The total number of stock symbols in a week were 656, with an average of 120 daily symbols.
* Here is a histogram breakdown per price of the stocks <include histogram here>
* The distribution of the stocks per % gains has an mean value of 50% gains, with a standard deviation of 20%
* etc etc

## Methods (this can be very very brief)
Data was collected using an AWS EC2 Ubuntu instance running a cron job 3 times a day.... etc etc  <you can keep this to 4 to 5 sentences.

## Links to deliverables
* Links to all the models used to generate final tables (links to github where your dbt sql statements are)
* A description of where in snowflake to find all the actual tables generated.



IMPORTANT:  In order for this report to be, say auto generated in an automated way in the future, you must show the links to the models.
The data you present here, should be obtainable from the snowflake tables.  In other words, please do not push your normalized data to snowflake,
then proceed to run sql to get the answers, put those answers in a pdf, and not have a trail of how to reproduce this on an ongoing basis.
From what I've seen, most projecvts are either ongoing, or recurring, so you want to be ready to automate the reports too.
