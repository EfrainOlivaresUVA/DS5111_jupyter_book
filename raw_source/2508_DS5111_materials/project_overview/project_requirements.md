# Project Requirements

ACME Financial Inc. (your employer), want's to start using the information found at several sites regarding trending stocks.
These sites have lists of most-traded, highest-gains, highest-loss stocks for a particular day.
The data is updated by the minute typically.
The personell at ACME is not very familiar with the content and would like you to explore surface level to provide a synopsis of what the data can offer.

The questions the managers have are the following:
* How many stocks are reviewed or listed on these sites on any given day?
* What does the histogram of the price versus number of stocks look like?
* What does the distribution of the gains look like. In other words, describe the %gains as a normal distribution and find the mean and standard deviation for one week's worth of data.
* Of all the stocks coming through in a week, collect the stocks that recurr the most (if any, maybe a stocks shows up once and that's it).

# Methods

## Automation
* A VM is to be set up to download the data three times a day, at the opening bell, midway through the trading day, and at the closing bell.  That should be 15 data sets.
* The data should be normalized, since we'll be collecting data from 2 sources with different format.
* The code should be set up so that is trivial to add a third source.

## Data processing and storage
* The data collected, once normalized will be pushed to snowflake
* A dbt project will contain models (data transformations) from the normalized data to separate final tables, each of which will answer one of the questions.

## Final Report
A final report should bind your results together, and contain
* links to the models used in dbt for each of the answer tables
* A one page document with a recap of your findings, a histogram and any other details you want to add.
* It should in clude a section on methods where, at a very very high level, describe how the data was collected and processed.
