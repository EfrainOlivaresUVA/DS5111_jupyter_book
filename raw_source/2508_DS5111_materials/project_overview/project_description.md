# DS5111 Project Description

The purpose of this project is to:
* Give you an end to end experience of all the processes around Data Science
* Give you hands on experience with tools you may not be directly using, but most likely will rely on during your work.
* Give you a high level view of where you will fit into a typical organization as a Data Scientist.
* building a data engineering pipeline to process raw data and obtain an answer to a question.

As a typical data pipeline, raw data comes in on one end, and output (answer data) comes out the other.  The question will be covered in a separate document.

More than one department, practices, technology stacks are usually involved.  As a Data Scientist you are usually involved in the last few steps.
The steps that involve dbt is most lilely where you would find yourself.
The setting up of the VMs, CI/CD, Snowflake and some of the github action automation would most likely be Devops, Data-Engineering.

## The following is an overview of the pipeline
Most Data Scientists, and Data Analysts are active in the areas involving dbt and snowflake.  This is not a hard line though.
I've seen Data Science teams where the CI/CD, coding, deploying automation and managing Snowflake is part of their process.
```mermaid
sequenceDiagram
    base_repo ->> base_repo: code for data collect and process
    base_repo ->> base_repo: write tests and lint code
    base_repo ->> github_actions: automate tests and linter for CI/CD
    github_actions ->> base_repo: provide constant feedback
    base_repo ->> external_sites: data collection for a week
    external_sites ->> base_repo: raw_data
    base_repo -> base_repo: normalize_data
    base_repo -> base_repo: install dbt_project
    base_repo ->> snowflake: dbt load data to snowflake
    base_repo ->> dbt_project: dbt write sql to process data and test data
    base_repo ->> dbt_project: dbt write models
    base_repo ->> snowflake: dbt use models to generate final answer data
```
