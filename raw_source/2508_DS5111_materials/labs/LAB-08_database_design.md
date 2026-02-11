# UVA School of Data Science

# DS5111 Software Skills and Automation

Database Project: Daily Stock Gainer List Analysis

## Summary
An investing firm wants to analyze the daily list of 'gainers' on several financial news site.
The aim of the analysis has several purposes.

* Create a presentation/view of a week's worth of data to present to non financial stakeholders.
    - What is in these reports?
    - What is the general distribution of prices, volume etc in a given day, week
    - Are there symbols that repeat?  is there a pattern?
    - Any other graphs, features you can find that help someone 'grok' what these tables are

In subsequent labs, we will push the data collected over spring break to initiate a database in Snowflake.
Then we will have a follow up lab to process that raw data to create any sustaining, supporting tables for analysis.
Finally, as part of that second lab, you'll create final tables, which are part of the delivarable.

Note that I will provide yearly 'candlestick' data for any symbols you need to dive further into analysis.

The final project should include:
* An entity relationship diagram, (written in mermaidjs), of how you constructed your intermediate tables
* SQL statements in DBT (Data Build Tool) for converting raw data into intermediate tables
* A set of intermediate tables that result from the SQL statements just mentioned.
* A second set tables in snowflake generated either by more SQL in snowflake
* A report explaining what is in the final tables, and accompanied by any graphs, images as needed.

# Part 1:  The Entity Relationship Diagram (ERD)
You will write this in mermaidjs.
There are plenty of other tools, but one of the side goals of this lab is to get used to working in github itself.
ERD diagrams are supported by Github's Markdown features and thus make an efficient addition to your toolbox.
Aside from ERD, you will find there are other types of graphs that will be useful via mermaid js.

Take a look at the [mermaidjs.live](https://mermaid.live/edit#pako:eNqtUcFOwzAM_RXL4gBSKrWIsa0HTly5sBsLB6_x2ow2qdJkWjXt30mbji8gh5f37Bc7sq9YWcVYojQQz2WsGnI-O7CnFPHatwwSd9TyAJ98ZhNY3u0ZXfQA-xMZAUc-COjICaDeTWwUcApmgjbGQi1g4F6ArbwAY88CFFffqdCYCklcGsCjNvDwJBFe8jyHLHuDoogsuQ_kYL-KUsDrjOvVhJvnCbczL_J0FXlSKTXjZs6s_54vX2i14f-sigI7dh1pFad7nXpI9A13cXhlpIrczzTGW_RR8HY3mgpL7wILDL0iz--aakfdPchKe-s-0rbmpQl0NtQNlkdqh-joyXxZ2y369gs444Ie)

If you go to the left menu, `Sample Diagrams` and select ER you will see an example diagram.

The diagram generated on the right is created by the sample text
```
erDiagram
    CUSTOMER }|..|{ DELIVERY-ADDRESS : has
    CUSTOMER ||--o{ ORDER : places
    CUSTOMER ||--o{ INVOICE : "liable for"
    DELIVERY-ADDRESS ||--o{ ORDER : receives
    INVOICE ||--|{ ORDER : covers
    ORDER ||--|{ ORDER-ITEM : includes
    PRODUCT-CATEGORY ||--|{ PRODUCT : contains
    PRODUCT ||--o{ ORDER-ITEM : "ordered in"
``` 

You can dive into the documentation (which should not be very long) to understand the symbols and their connectors.

Your goal is to start with a representation of the raw data and indicate how you will combine the weeks worth of csv into new tables.
These tables should be better set up questions like the ones presented at the outset.

For example, say I want to focus on `do any symbols repeat`, and if so provide some indication of what that looks like.
You could create a table which has a colunm for the symbol, another for the number of times that repeated.
You might have additional columns of the times it repeated.
Note that you could probably do this in one fell swoop with R or python, but we want the intermediate tables as much as the final ones.
So if say you wanted to create a histogram, you should be able to create a table that represents the histogram and then just plot that.
Any final plots/reports we can do by grabbing the final tables and creating said plots on our VM.

Remember that you'll have additional raw data.  For each symbol you would have a csv file with columns
* symbol
* date
* high
* low
* open
* close
* volume
These are the typical candle stick chart data.  You can use these tables to find correlation or other features you might come up with.

However, back to this lab's assignment.  The ERD should detail how your raw data will be processed into intermediate and final tables.

**The main goal of creating the intermediate tables and final tables is to make it easier to answer a question**

So start with the end in mind and work back.  Stick to a couple of simple questions, see what you would need in the final tables.
Then reverse engineer what your intermediate tables would have to look like etc.

Points: 10 for an ERD mermaidjs, along with a description of why you've designed it the way you did AND use cases to support that.

Use a new branch for this assignment and create an ERD.md file in the root of your repository.

Naming: `LAB-08_erd_diagram`


# Example of outline of report to go with ERD diagram

* Title
    - Short paragraph describing what the report presents.  Should be a few sentences.  Just a few lines.  Why are we doing this?

* Use cases:
    - Picking recurring stocks.  The data has some recurring symbols that may be of interest to pick stocks that show up frequently.
    - Price ranges.  Plots of the data are presented in order to understand what the composition is in terms of cost per share.
    - Etc

* Methods
Paragraph describing how data was processed

* Summary (Another short paragraph)
   - Covered all bases?
   - Was there other data that could lead to more interesting results?
   - Does the data generated prove useful for our goal of understanding what is in the gainers and how one would usethem?

