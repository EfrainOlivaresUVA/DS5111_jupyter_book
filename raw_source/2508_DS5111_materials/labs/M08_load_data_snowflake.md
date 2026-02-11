# UVA School of Data Science

# DS5111 Software Skills and Automation

# Lab 8 Exploring the seeds function, adding a test, loading raw data to Snowflake

## Loading RAW data
In this section we want to load the data we collected.  This will be our RAW data.
For organization, we'll create a new schema and load all our tables there.

**NB:** In a work setting, another department would do this by creating a Snowflake STAGE.
A Stage is a data store location **JUST OUTSIDE** Snowflake's reach.
Typical stages include cloud storage like AWS S3, and the equivalent for Azure, Google etc.
For input stages we can have automation pick up data when dropped into an S3 bucket and ingested into Snowflake.
Similarly for output stages, final data can be packaged as csv and other formats and dropped out to an S3 bucket.

Given our limited setup we're going to take a short cut.
Since the seeds directory is also a 'STAGE', we'll use that to push our data into Snowflake.
In order to do this though we'll have to do a quick switch in our config file so we temporarily write to a different schema.

Before getting started, what you'll need:
* The csv sheets you collected over Reading Days.
* Have your AWS instance up and running
* Log into your snowflake account

We're going to do this in steps...
* We're going to switch to a new schema, push a tiny test csv to make sure things work
* Then we'll delete the test table and push our RAW data
* Verify we can see and query our RAW data
* Switch back to our original schema

## Testing the seed function
* Activate your virtual environment
* Go to the directory created when you ran `dbt init` in the last lecture.
* On your VM, use your editor of choice, I'll use vim.  Execute `vim ~/.dbt/profiles.yml`
* Change the line with your schema name and use your `uvaid` in all caps for the schema, i.e. `schema: DPY8WQ` (but use YOUR id instead of mine).
* Save your file
* Execute `dbt debug` and insure we are still connecting
* create a tiny sample csv in `seeds/` directory and name it `numbers.csv`.  NB:! Do not call it `sample.csv` (that seems to be a reserved name and it will fail... don't ask me how I know)
```
en,sp,fr,de
one,uno,un,einz
two,dos,deux,zwei
three,tres,trois,drei
```
* Execute `dbt seed`
* Refresh the snowflake interface, you shoulud see a new schema and the table in it.
* If all good, use your Snowflake Worksheet and execute and `USE DATABASE DS2508; DROP TABLE <UVAID>.NUMBERS;`



## Testing out using our imported data to create new tables
We'll use our tiny `numbers` table to try out using raw data to verify things are working and to start peeking at how models work in dbt.

The structure of the underlying `models` directory should look like:
```
models/
└── example
    ├── my_first_dbt_model.sql
    ├── my_second_dbt_model.sql
    └── schema.yml
```

Let's add a third model using our test numbers.
* Create a new file under `models/example/`.  Call it `french.sql`.  I.e. `vim models/example/french.sql`
* Add the following into the file
```sql
SELECT FR 
FROM DS2508.<UVAID>.NUMBERS;
```
* Save the file and execute `dbt run`.  It should **fail**
    - **NB:!!!**  Dbt does **NOT** like the ';' after sql statements!
* Let's remove it and re-execute `dbt run`
```sql
SELECT FR 
FROM DS2508.<UVAID>.NUMBERS
```
* Now refresh your Snowflake view and you should see a new table `french` with the expected content.

## Adding a default test to our table
DBT also serves as a way to test your data.  So let's add a default test to our new table to try that out as well.

The four default tests are `not_null`, `unique`, `accepted_values` and `relationships`.
The first three a very direct and obvious, so let's use those for a trial run.

Under the models directory we saw a `schema.yml` file.
```yaml

version: 2

models:
  - name: my_first_dbt_model
    description: "A starter dbt model"
    columns:
      - name: id
        description: "The primary key for this table"
        data_tests:
          - unique
          - not_null

  - name: my_second_dbt_model
    description: "A starter dbt model"
    columns:
      - name: id
        description: "The primary key for this table"
        data_tests:
          - unique
          - not_null
```
The section `data_tests` is applying those out of the box tests to their sample tables.  Let's add a new section...
```yaml
  - name: french 
    description: "test french table"
    columns:
      - name: FR 
        description: "The primary key for this table"
        data_tests:
          - unique
          - not_null
```
* Now run `dbt test` to execute the tests
* You should see lines like `4 of 10 PASS not_null_french_FR ................................................ [PASS in 0.24s]`

Finally, let's add a failing test
```yaml
  - name: french 
    description: "test french table"
    columns:
      - name: FR 
        description: "The primary key for this table"
        data_tests:
          - unique
          - not_null
          - accepted_values:
              values:  ['un', 'deux', 'troi']
```
* and execute `dbt test`.
* Now remove the `'trois'` from the list and run `dbt test`.  It should fail as we've told it that value should not be found.


## Continue the lab by pushing your data into Snowflake (10 points)
* Now copy your data files into the seeds directory
* Execute `dbt seed`
* If there are error messages we may need to update the tables.  Snowflake will hickup on things like:
    - header names starting with a number
    - spaces in header names
    - invalid csv syntax
* Once we fix those issues we should have our tables imported to Snowflake.



