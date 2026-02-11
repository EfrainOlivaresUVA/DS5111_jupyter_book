# UVA School of Data Science

# DS5111 Software Skills and Automation

Snowflake 1: Install DBT and connect to Snowflake 

## Summary
This lab is intended to set up the tools DBT and Snowflake.
We'll install DBT on your VM, and log into Snowflake.
We'll then run some checks to make sure both tools are working and connected to each other.
Afterwards you should have a sandbox to familiarize yourself with Snowflake and DBT.


In the previous labs you collected data and then devised an ERD plan process the data to answer specific questions.
The data you collected, and transform in your ERD will eventually be loaded into Snowflake via DBT
That is where it will be using SQL.  So part of this sandbox setup should allow you to play with SQL on Snowflake.


For this lab, you'll have a list of things to check off to make sure things are working.
Then, during the week, you can start exploring and hopefully jump to loading your data via the `seed` function in DBT.

That should set you up for the final step, to process your data and create your final report.

# Logging in to Snowflake
I have set up a Snowflake account so all you really need is to log in.
In a work setting, the Data Engineering team would be setting up and maintaining the Snowflake account.
Your goal here is to learn how to use it, as it is very likely you will use this, or a tool just like it.

An account should have already been set up.
* Link to snowflake instance: https://rja95216.snowflakecomputing.com/
* User Name: your uva email address
* User Pass: `DS5111<your UVA ID>`.  For example, in my case that would be `DS5111dpy8wq`

# Installing and setting up DBT-Snowflake connection

* Enter a Number: 1 # should be the only option
* account: rja95216 
* user: your uva email address
* password: `DS5111<uvaid>`
* role: `DS5111_DBT`
* warehouse: `COMPUTE_WH`
* database: `DATA_SCIENCE`
* schema: `<uvaid>`
* threads: 1

Config file was created in ~/.dbt/profiles.yml

Now while in your repository, create a sub directory for your project.
Then run `dbt debug` from the **DBT** project folder root.
If all went well you should see green indicating a good connection.

# Testing out Snowflake 
Use the Snowflake documentation site https://docs.snowflake.com/, and the reading assigned to get oriented with the basic features.

* Create a SQL Worksheet and name it with your uvaid.
* Type the following in your worksheet:
```sql
USE DATABASE DATA_SCIENCE;
CREATE SCHEMA <uvaid>;
```
* Place the cursor on the left side of a line and hit CTL-ENTER.  Do this for each line.
* Look up under the database `DATA_SCIENCE` and you should now see your schema.
* Add this line
```sql
create or replace TRANSIENT TABLE DATA_SCIENCE.ABC1234.MY_FIRST_DBT_MODEL (
    ID NUMBER(1,0)
);
```
* Execute the line like we did the previous two lines.
* Verify the table was created under the schema

# 10 points
* Logged into snowflake and created your schema under the `DATA_SCIENCE` database
* Installed dbt-core and dbt-snowflake via your requirements.txt/makefile update job
* Created a test project with `dbt init`
* Ran `dbt debug` and got green for a tested connection
* Ran `dbt run` from the root of your dbt project and verified a test table was created on the DBT side.
* Explore the models directory in your new dbt sub folder, identify where the sql code was that created the test table.
